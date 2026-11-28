import pytest
import game.skate as mod

CASES = [
    ("skt_board_sweep", (1,)),
    ("skt_grind_latch", (1,)),
    ("skt_input_resample", (1,)),
    ("skt_camera_collide", (1,)),
    ("skt_texture_generation", (1,)),
    ("skt_replay_determinism", (1,)),
    ("skt_bowl_graph", (1,)),
    ("load_skate", (1,)),
    ("build_skate", (1,)),
    ("step_skate", (1,)),
    ("validate_skate", (1,)),
    ("metrics_skate", (1,)),
    ("audit_skate", (1,)),
    ("fallback_skate", (1,)),
    ("determinism_skate", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
