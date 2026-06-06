import amdsmi
import json


def main():
    metrics: dict = {}
    try:
        amdsmi.amdsmi_init(amdsmi.AmdSmiInitFlags.INIT_AMD_GPUS)
        device = amdsmi.amdsmi_get_processor_handles()[0]
        breakpoint()



    except amdsmi.AmdSmiException:
        print("AmdSmi init failed\nNo AMD CPU/GPU detected.")



    finally:
        amdsmi.amdsmi_shut_down()






if __name__ == "__main__":
    main()

