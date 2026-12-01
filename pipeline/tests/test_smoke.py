import bf_core
import bf_pipeline


def test_pipeline_imports_with_core():
    assert bf_pipeline is not None
    assert bf_core is not None
