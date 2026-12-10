"""Coordinated release identities and logical ownership, not runtime authority.

Capabilities here describe code ownership. Advertising or installing a module
does not authenticate it or grant deployment, training or execution permission.
Only these four identities participate in active releases. Retired repository
names are not capability aliases or independent services.
"""
from types import MappingProxyType


# Protocol IDs remain stable; repository ownership follows docs/OWNERSHIP.md.
OWNER_REPOSITORIES = MappingProxyType({
    'market_data': 'YehorBabenko88/bybit-cluster-grid',
    'math': 'YehorBabenko88/math',
    'terminan': 'YehorBabenko88/Terminan',
    'unified_system': 'YehorBabenko88/unified-system',
})
OWNER_CAPABILITIES = MappingProxyType({
    'unified_system': ('release_orchestration', 'module_compatibility', 'deployment_lifecycle'),
    'market_data': ('market_capture', 'footprint_storage', 'source_dataset_sealing'),
    'math': ('scientific_graph_execution', 'numerical_kernels', 'strategy_execution',
             'backtesting', 'strategy_training', 'research_result_sealing',
             'microstructure_analytics', 'paper_session_analytics'),
    'terminan': ('research_presentation', 'fleet_presentation'),
})
MODULE_IDS = frozenset(OWNER_CAPABILITIES)
