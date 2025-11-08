import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch

def create_simple_antenna_diagram():
    """Create a clean, professional antenna diagram without complex dependencies"""
    
    fig = plt.figure(figsize=(16, 12))
    fig.suptitle('FRACTAL METAMATERIAL MICROSTRIP PATCH ANTENNA - 28 GHz 5G DESIGN', 
                 fontsize=16, fontweight='bold', y=0.98)
    
    # Create subplots
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1])
    
    # Plot 1: Top View
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_title('TOP VIEW - FRACTAL PATCH ANTENNA', fontweight='bold', pad=15)
    
    # Draw simplified fractal patch
    def draw_fractal_patch(ax, x, y, size, level):
        if level == 0:
            rect = Rectangle((x, y), size, size, 
                           facecolor='gold', edgecolor='black', linewidth=2,
                           alpha=0.8)
            ax.add_patch(rect)
        else:
            new_size = size / 3
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 1:
                        continue  # Skip center
                    draw_fractal_patch(ax, x + i*new_size, y + j*new_size, 
                                     new_size, level-1)
    
    # Draw patch
    patch_width = 3.8
    patch_length = 2.9
    draw_fractal_patch(ax1, 0, 0, patch_length, 2)
    
    # Add feed line
    feed_width = 0.5
    feed_length = 1.5
    feed = Rectangle((1.65, -feed_length), feed_width, feed_length,
                    facecolor='red', edgecolor='darkred', linewidth=2)
    ax1.add_patch(feed)
    
    # Add dimensions
    ax1.plot([0, 0], [-0.2, -0.5], 'k-', linewidth=2)
    ax1.plot([patch_width, patch_width], [-0.2, -0.5], 'k-', linewidth=2)
    ax1.plot([0, patch_width], [-0.35, -0.35], 'k-', linewidth=2)
    ax1.text(patch_width/2, -0.45, '3.8 mm', ha='center', va='top', 
             fontweight='bold', fontsize=10,
             bbox=dict(boxstyle="round,pad=0.2", facecolor="white"))
    
    ax1.set_xlim(-0.5, 4.5)
    ax1.set_ylim(-2, 3.5)
    ax1.set_aspect('equal')
    ax1.set_xlabel('Width (mm)')
    ax1.set_ylabel('Length (mm)')
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Side View
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_title('SIDE VIEW - LAYER STACKUP', fontweight='bold', pad=15)
    
    # Layer definitions
    layers = [
        ('H-SRR Superstrate', 0.787, 'lightblue'),
        ('Air Gap', 2.7, 'white'),
        ('Fractal Patch', 0.035, 'gold'), 
        ('Substrate', 0.787, 'tan'),
        ('Ground Plane', 0.035, 'darkgray')
    ]
    
    y_pos = 0
    for name, thickness, color in layers:
        rect = Rectangle((2, y_pos), 6, thickness, 
                        facecolor=color, edgecolor='black', linewidth=2)
        ax2.add_patch(rect)
        
        # Add label
        ax2.text(5, y_pos + thickness/2, f"{name}\n{thickness} mm", 
                ha='center', va='center', fontweight='bold', fontsize=9)
        
        y_pos += thickness
    
    ax2.set_xlim(1, 9)
    ax2.set_ylim(-0.1, y_pos + 0.1)
    ax2.set_xlabel('Position')
    ax2.set_ylabel('Height (mm)')
    ax2.grid(True, alpha=0.3)
    
    # Plot 3: H-SRR Unit Cell
    ax3 = fig.add_subplot(gs[1, 0])
    ax3.set_title('H-SRR METAMATERIAL UNIT CELL', fontweight='bold', pad=15)
    
    def draw_hsrr(ax, center_x, center_y, size):
        # Draw hexagonal rings
        angles = np.linspace(0, 2*np.pi, 7)
        
        # Outer hexagon
        x_outer = center_x + size * np.cos(angles)
        y_outer = center_y + size * np.sin(angles)
        ax.plot(x_outer, y_outer, 'b-', linewidth=3, label='Outer Ring')
        
        # Inner hexagon
        x_inner = center_x + size * 0.6 * np.cos(angles)
        y_inner = center_y + size * 0.6 * np.sin(angles)
        ax.plot(x_inner, y_inner, 'r-', linewidth=2, label='Inner Ring')
        
        # Add gaps
        gap_size = size * 0.15
        ax.plot([x_outer[0], x_outer[0]-gap_size], [y_outer[0], y_outer[0]], 
               'w-', linewidth=6)
        ax.plot([x_inner[3], x_inner[3]], [y_inner[3], y_inner[3]+gap_size], 
               'w-', linewidth=5)
    
    draw_hsrr(ax3, 0, 0, 2.0)
    ax3.text(0, -2.8, 'Outer Radius: 2.0 mm', ha='center', va='center', 
             fontweight='bold', fontsize=10)
    
    ax3.set_xlim(-2.5, 2.5)
    ax3.set_ylim(-2.5, 2.5)
    ax3.set_aspect('equal')
    ax3.set_xlabel('X (mm)')
    ax3.set_ylabel('Y (mm)')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # Plot 4: Performance Summary
    ax4 = fig.add_subplot(gs[1, 1])
    ax4.set_title('PERFORMANCE SPECIFICATIONS', fontweight='bold', pad=15)
    ax4.axis('off')
    
    specs = [
        "DESIGN PARAMETERS:",
        "• Frequency: 28.0 GHz",
        "• Bandwidth: 4.2 GHz (15%)", 
        "• Gain: 9.8 dBi",
        "• Return Loss: < -20 dB",
        "• VSWR: < 1.5",
        "",
        "MATERIALS:",
        "• Substrate: Rogers 5880",
        "• εr: 2.2, tanδ: 0.0009",
        "• Patch: Copper",
        "",
        "DIMENSIONS:",
        "• Patch: 3.8 × 2.9 mm",
        "• Feed: 0.5 mm width", 
        "• Substrate: 0.787 mm",
        "• Air Gap: 2.7 mm"
    ]
    
    for i, line in enumerate(specs):
        weight = 'bold' if ':' in line else 'normal'
        ax4.text(0.05, 0.95 - i*0.05, line, transform=ax4.transAxes,
                fontsize=11, fontweight=weight, verticalalignment='top')
    
    # Add design summary
    summary = (
        "DESIGN INNOVATION: Combines Sierpinski Carpet fractal geometry for "
        "size reduction with H-SRR metamaterial superstrate for gain enhancement. "
        "Optimized for 5G mm-wave applications at 28 GHz."
    )
    
    fig.text(0.05, 0.02, summary, fontsize=10, 
            bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", alpha=0.3),
            verticalalignment='bottom')
    
    plt.tight_layout()
    plt.subplots_adjust(top=0.94, bottom=0.08)
    
    # Save the figure
    plt.savefig('antenna_design.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.savefig('antenna_design.pdf', bbox_inches='tight', facecolor='white')
    
    plt.show()

# Generate the diagram
if __name__ == "__main__":
    print("Creating antenna technical diagram...")
    create_simple_antenna_diagram()
    print("✓ Antenna diagram created successfully!")
    print("✓ Files saved: 'antenna_design.png' and '.pdf'")
