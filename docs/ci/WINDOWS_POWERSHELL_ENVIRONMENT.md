# Windows PowerShell builtin discovery

The backend invokes the WinAPI-derived, hash-bound System32 Windows PowerShell executable with a small environment. Bounded experiments reproduced first-command discovery stalls on GitHub Windows Server 2022 and 2025. Delta minimization isolated the runner's prepared PSModuleAnalysisCachePath as a performance dependency. Merely disabling the cache with NUL did not remove the discovery scan. PATH, COMSPEC and stdin hypotheses were also rejected by controls.

The backend instead explicitly imports the built-in Microsoft.PowerShell.Utility and Microsoft.PowerShell.Management manifests from the read-only PowerShell PSHOME location. It does not import a module by an untrusted search path or inherit a parent cache. Utility supplies Add-Member/Add-Type; Management supplies Join-Path and filesystem commands. Existing executable verification, source admission, execution policy, signature checks and all 15/30/60-second bounds remain unchanged.

The diagnostic invokes the original inert registry-object and child-exit tests; it creates no service and performs no registry or ACL operation. Original cold-environment failures remain recorded separately from candidate results. Native installation and physical acceptance remain separate release gates.

Microsoft describes the PowerShell 5.1 module-analysis file cache: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_windows_powershell_5.1?view=powershell-5.1#module-analysis-cache
