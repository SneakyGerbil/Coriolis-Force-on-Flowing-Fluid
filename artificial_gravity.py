import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

#Constants & Set up
g_lunar = 1.625
g_earth = 9.81  
container_height = 0.4
container_end= .2
container_width = 0.1
pour_width = 0.02       
dt = 0.01               
simulation_time = 3     
num_particles = 200    

def simulate_water_pour(gravity_vector, omega=0, radius=50, rotation=False):
    initial_pos = [0, container_end]
    
    particles = []
    release_times = np.linspace(0, simulation_time * 0.8, num_particles)
    
    for t_release in release_times:
        x0 = initial_pos[0] + (np.random.random() - 0.5) * pour_width
        y0 = initial_pos[1]
        
        vx0 = (np.random.random() - 0.5) * 0.05
        vy0 = 0
        
        particles.append({
            'release_time': t_release,
            'positions': [],
            'active': False,
            'pos': [x0, y0],
            'vel': [vx0, vy0]
        })
    
    #particle motion
    times = np.arange(0, simulation_time, dt)
    for t in times:
        for particle in particles:
            if t >= particle['release_time'] and not particle['active']:
                particle['active'] = True
            
            if particle['active']:
                x, y = particle['pos']
                vx, vy = particle['vel']
                
                #Forces
                if rotation:
                    # Centrifugal acceleration  omega²r
                    centrifugal_magnitude = omega**2 * radius
                    
                    a_centrifugal_y = -centrifugal_magnitude
                    
                    # Corilios effect-> 2*omega*v
                    a_coriolis_x = 2 * omega * vy
                    a_coriolis_y = -2 * omega * vx
     
                    ax = gravity_vector[0] + a_coriolis_x
                    ay = gravity_vector[1] + a_centrifugal_y + a_coriolis_y

                else:
        
                    ax = gravity_vector[0]
                    ay = gravity_vector[1]

                vx += ax*dt
                vy += ay*dt
                x += vx *dt
                y += vy*dt
        
                
                particle['pos'] = [x,y]
                particle['vel'] = [vx, vy]
                particle['positions'].append([x,y])
    
    return particles

def draw_container(ax, position):
    container = Rectangle(
        (position[0] - container_width/2, position[1] - container_height/2),
        container_width, container_height/2,
        linewidth=1, edgecolor='black', facecolor='lightblue', alpha=0.5
    )
    ax.add_patch(container)


def run_simulation():
    try:
        rpm = float(input("Enter rotation rate in RPM: "))
        radius = float(input("Enter radius from center of space station in meters: "))
        print(f"Simulating fluid pouring with {rpm}RPM rotation at {radius}m radius...")
        
        omega = rpm * 2 * np.pi / 60  # formula for artificial gravity pour: 2v(pi/60)
        artificial_g = (omega**2 * radius) / g_earth  # fraction of earth gravity: ( r omega^2 ) / g
        
    except ValueError:
        print("Invalid input. Using default values of 2RPM and 50m radius.")
        rpm = 2
        radius = 50
        omega = rpm*2 * np.pi / 60
        artificial_g = (omega**2 * radius) / g_earth
        print(f"Artificial gravity at this radius and rotation: {artificial_g:.2f}g")
    
    # Convert RPM to rad/s
    omega = rpm*2 * np.pi / 60
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Earth gravity sim
    gravity_earth = [0, -g_earth]
    particles_earth = simulate_water_pour(gravity_earth)
    
    # Trajectories for Earth gravity
    for particle in particles_earth:
        if len(particle['positions']) > 0:
            positions = np.array(particle['positions'])
            ax1.plot(positions[:, 0], positions[:, 1], 'b-', alpha=0.1)
    
    # Draw container for Earth gravity
    draw_container(ax1, [0, container_height])
    ax1.set_xlim(-0.5,0.5)
    ax1.set_ylim(-0.1, container_height + 0.1)
    ax1.set_title("Earth Gravity Fluid Pour")
    ax1.set_xlabel("X Distance(m)")
    ax1.set_ylabel("Y Distance(m)")
    ax1.grid(True)
    
    # Artificial gravity simulation with user-specified radius
    gravity_artificial = [0, 0]  
    particles_artificial = simulate_water_pour(gravity_artificial, omega=omega, radius=radius, rotation=True)
    
    # Plot trajectories for artificial gravity
    for particle in particles_artificial:
        if len(particle['positions']) > 0:
            positions = np.array(particle['positions'])
            ax2.plot(positions[:, 0], positions[:, 1], 'r-', alpha=0.1)
    
    # Draw container for artificial gravity
    draw_container(ax2, [0, container_height])
    
    ax2.set_xlim(-0.5, 0.5)
    ax2.set_ylim(-0.1, container_height + 0.1)
    ax2.set_title(f"Artificial Gravity Water Pour\n({rpm} RPM, {radius}m radius, {artificial_g:.2f}g)")
    ax2.set_xlabel("X position (m)")
    ax2.grid(True)
    
    plt.tight_layout()
    plt.show()
    
#run the sim
run_simulation()