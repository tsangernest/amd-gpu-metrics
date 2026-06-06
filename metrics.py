import amdsmi
import json
import sys


def main():
    metrics: dict = {}

    try:
        amdsmi.amdsmi_init(amdsmi.AmdSmiInitFlags.INIT_AMD_APUS)
        device_handle_name = amdsmi.amdsmi_get_processor_handles()[0]
        vram = amdsmi.amdsmi_get_gpu_vram_usage(device_handle_name)
        metrics = metrics | vram
        json_response = json.dumps(metrics)

    except amdsmi.AmdSmiException:
        print("AmdSmi init failed\nNo AMD CPU/GPU detected.")

    finally:
        amdsmi.amdsmi_shut_down()


if __name__ == "__main__":
    main()
    sys.exit(0)

