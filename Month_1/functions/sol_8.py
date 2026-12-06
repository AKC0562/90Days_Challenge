#8 Function with **kwargs for n number of key, value pairs

def k_v(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}:{value}")


k_v(name="Bishimber", kaun_tha="phatic ka mama")