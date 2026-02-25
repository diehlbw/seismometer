"""
Backward-compatibility shim.

``core/autometrics`` has been moved to ``seismometer.autometrics`` to resolve a
layer-boundary violation (``core/`` must not import from ``configuration`` or
``data``).  This module re-exports everything from the new location so that
existing ``from seismometer.core.autometrics import ...`` statements continue to
work without modification.

New code should import directly from ``seismometer.autometrics``.
"""

from seismometer.autometrics import (  # noqa: F401
    AutomationManager,
    _call_cohort_dict_function,
    _call_cohortless_function,
    _call_single_cohort_function,
    _call_transform,
    _dispatch_appropriate_call,
    _store_call_parameters,
    _transform_item,
    automation_function_map,
    do_export,
    do_one_export,
    export_automated_metrics,
    extract_arguments,
    get_function_args,
    initialize_otel_config,
    preview_automation,
    store_call_parameters,
    telemetry_config,
)
