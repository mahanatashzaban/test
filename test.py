import numpy as np
import matplotlib.pyplot as plt

class FDTD2D_TMz:
    def __init__(self, size_x, size_y, dx, dy, dt, total_time):
        self.nx, self.ny = size_x, size_y
        self.dx, self.dy = dx, dy
        self.dt = dt
        self.nt = int(total_time / dt)
        
        # Field components - all same shape
        self.Ez = np.zeros((self.nx, self.ny))
        self.Hx = np.zeros((self.nx, self.ny))
        self.Hy = np.zeros((self.nx, self.ny))
        
        # Material parameters
        self.epsilon_r = np.ones((self.nx, self.ny))
        self.mu_r = np.ones((self.nx, self.ny))
        
        # Constants
        self.c = 3e8
        self.eps_0 = 8.854e-12
        self.mu_0 = 4 * np.pi * 1e-7

    def update_H(self):
        """Update magnetic field components - FIXED VERSION"""
        # Update Hx using central differences
        self.Hx[:, :-1] = self.Hx[:, :-1] - (self.dt / (self.mu_0 * self.mu_r[:, :-1])) * (
            (self.Ez[:, 1:] - self.Ez[:, :-1]) / self.dy
        )
        
        # Update Hy using central differences
        self.Hy[:-1, :] = self.Hy[:-1, :] + (self.dt / (self.mu_0 * self.mu_r[:-1, :])) * (
            (self.Ez[1:, :] - self.Ez[:-1, :]) / self.dx
        )

    def update_E(self, source_func, t):
        """Update electric field component - FIXED VERSION"""
        # Calculate curl of H properly
        curl_H = np.zeros_like(self.Ez)
        
        # dHy/dx - dHx/dy
        curl_H[1:-1, 1:-1] = (
            (self.Hy[1:-1, 1:-1] - self.Hy[:-2, 1:-1]) / self.dx - 
            (self.Hx[1:-1, 1:-1] - self.Hx[1:-1, :-2]) / self.dy
        )
        
        # Update Ez
        self.Ez += (self.dt / (self.eps_0 * self.epsilon_r)) * curl_H
        
        # Add source
        src_x, src_y = self.nx // 2, self.ny // 3
        self.Ez[src_x, src_y] += source_func(t)

    def run_simulation(self):
        print("Starting 2D FDTD Simulation...")
        
        # Define a patch (region of different permittivity)
        patch_x1, patch_x2 = self.nx//2 - 8, self.nx//2 + 8
        patch_y1, patch_y2 = self.ny//2 - 12, self.ny//2 + 12
        self.epsilon_r[patch_x1:patch_x2, patch_y1:patch_y2] = 2.2

        def gaussian_source(t, t0=30e-12, spread=8e-12):
            return np.exp(-0.5 * ((t - t0) / spread)**2)

        # Run simulation
        for t in range(self.nt):
            self.update_H()
            self.update_E(gaussian_source, t * self.dt)
            
            # Display progress
            if t % 100 == 0:
                print(f"Progress: {t}/{self.nt}")

        # Plot final results
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Plot Ez field
        im1 = ax1.imshow(self.Ez.T, cmap='RdBu', extent=[0, self.nx*self.dx*1000, 0, self.ny*self.dy*1000])
        ax1.set_title('Electric Field (Ez) Distribution')
        ax1.set_xlabel('X (mm)')
        ax1.set_ylabel('Y (mm)')
        plt.colorbar(im1, ax=ax1, label='Ez Field Strength (V/m)')
        
        # Plot material structure
        im2 = ax2.imshow(self.epsilon_r.T, cmap='viridis', extent=[0, self.nx*self.dx*1000, 0, self.ny*self.dy*1000])
        ax2.set_title('Dielectric Structure (εr)')
        ax2.set_xlabel('X (mm)')
        ax2.set_ylabel('Y (mm)')
        plt.colorbar(im2, ax=ax2, label='Relative Permittivity')
        
        plt.tight_layout()
        plt.savefig('fdtd_results.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("Simulation Complete! Results saved as 'fdtd_results.png'")

# Run the simulation
if __name__ == "__main__":
    # Use smaller grid for stability
    sim = FDTD2D_TMz(size_x=80, size_y=80, dx=1e-4, dy=1e-4, dt=1.5e-13, total_time=1e-10)
    sim.run_simulation()
