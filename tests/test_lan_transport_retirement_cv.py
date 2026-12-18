"""E r102: one absolute deadline, even when retirement must acquire CV twice."""
import socket
import threading
import time
import unittest
from collections import deque
from unified_system.lan_transport import (Connection, LanTransport, TransportError,
    _retire_channels, _pending_channel_names)


def _connection(channels):
    c=object.__new__(Connection)
    c.owner=type('Owner',(),{'memory':type('Memory',(),{'release':lambda s,n:None})()})()
    c.channels=channels
    c.locks={name:threading.Lock() for name in channels}
    c.cv=threading.Condition(threading.RLock())
    c.closed=False;c.error=None;c.closed_event=threading.Event()
    c.outgoing=deque();c.incoming=deque()
    c.queued_bytes=c.reserved=c.control_held=0
    c.threads=[];c.readers={}
    return c


class RetirementCvDeadlineTests(unittest.TestCase):
    def pair(self):
        a,b=socket.socketpair()
        self.addCleanup(a.close);self.addCleanup(b.close)
        return a,b

    def hold_cv(self,c,seconds=.6):
        entered=threading.Event();release=threading.Event()
        def holder():
            with c.cv:
                entered.set();release.wait(seconds)
        thread=threading.Thread(target=holder,daemon=True);thread.start()
        self.assertTrue(entered.wait(2))
        return release,thread

    def test_cv_acquire_and_pending_enumeration_share_deadline(self):
        a,_=self.pair();c=_connection({'control':a})
        release,thread=self.hold_cv(c)
        try:
            start=time.monotonic();deadline=start+.10
            with self.assertRaisesRegex(TransportError,'SHUTDOWN_DEADLINE'):
                _retire_channels(c,deadline)
            self.assertLess(time.monotonic()-start,.35)
            self.assertNotEqual(a.fileno(),-1)
            start=time.monotonic();deadline=start+.10
            with self.assertRaisesRegex(TransportError,'SHUTDOWN_DEADLINE'):
                _pending_channel_names(c,deadline)
            self.assertLess(time.monotonic()-start,.35)
        finally:
            release.set();thread.join(2)
        _retire_channels(c,time.monotonic()+.5)
        self.assertEqual(a.fileno(),-1)

    def test_cv_reacquire_after_writer_lock_is_bounded_and_fail_closed(self):
        a,_=self.pair();c=_connection({'control':a})
        base=c.locks['control'];write_taken=threading.Event()
        cv_held=threading.Event();release=threading.Event()
        class GateLock:
            def acquire(self,timeout=-1):
                got=base.acquire(timeout=timeout)
                if got:
                    write_taken.set()
                    if not cv_held.wait(2):raise AssertionError('CV holder missing')
                return got
            def release(self):base.release()
        c.locks['control']=GateLock()
        def holder():
            if not write_taken.wait(2):return
            with c.cv:
                cv_held.set();release.wait(.6)
        thread=threading.Thread(target=holder,daemon=True);thread.start()
        try:
            start=time.monotonic()
            with self.assertRaisesRegex(TransportError,'SHUTDOWN_DEADLINE'):
                _retire_channels(c,start+.1)
            self.assertLess(time.monotonic()-start,.35)
            self.assertNotEqual(a.fileno(),-1)
        finally:
            release.set();thread.join(2)
        c.locks['control']=base
        _retire_channels(c,time.monotonic()+.5)
        self.assertEqual(a.fileno(),-1)

    def test_reconnect_under_transport_lock_is_deadline_bounded(self):
        a,_=self.pair();c=_connection({'control':a});c.closed=True
        transport=object.__new__(LanTransport)
        transport.lock=threading.RLock();transport.connections={'peer':c}
        release,thread=self.hold_cv(c)
        try:
            start=time.monotonic()
            with self.assertRaisesRegex(TransportError,'SHUTDOWN_DEADLINE'):
                transport.connect('peer',deadline=start+.1)
            self.assertLess(time.monotonic()-start,.35)
            self.assertTrue(transport.lock.acquire(blocking=False))
            transport.lock.release()
        finally:
            release.set();thread.join(2)

    def test_close_called_from_worker_requires_external_retirement(self):
        a,_=self.pair();c=_connection({'control':a})
        transport=object.__new__(LanTransport)
        transport.listener=None;transport.connections={'peer':c}
        outcomes=[]
        def run():
            try:transport.close()
            except TransportError as exc:outcomes.append(str(exc))
        worker=threading.Thread(target=run,daemon=True)
        c.threads=[worker];worker.start();worker.join(5)
        self.assertFalse(worker.is_alive())
        self.assertEqual(outcomes,['SHUTDOWN_DEADLINE'])
        transport.close();self.assertEqual(a.fileno(),-1)

if __name__=='__main__':unittest.main()
