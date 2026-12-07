import numpy as np


def euler_solver(model, V0, t_start, t_end, dt, params):
    # Generate time points
    times = np.append(np.arange(t_start, t_end, dt), t_end)

    # Create an array to store tumor volumes
    volumes = np.zeros(len(times))

    # Set the initial tumor volume
    volumes[0] = V0

    # Calculate tumor volume for each time step
    for i in range(1, len(times)):
        step = times[i] - times[i - 1]

        growthrate = model(
            times[i - 1],
            volumes[i - 1],
            *params
        )

        volumes[i] = volumes[i - 1] + step * growthrate

    return times, volumes