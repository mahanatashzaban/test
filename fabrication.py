import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch, Circle
import matplotlib.transforms as transforms

def create_fabrication_diagram():
    """Create a detailed diagram of the microstrip antenna fabrication process"""
    
    fig = plt.figure(figsize=(18, 12))
    fig.suptitle('MICROSTRIP PATCH ANTENNA FABRICATION PROCESS', 
                 fontsize=20, fontweight='bold', y=0.98)
    
    # Create grid for subplots
    gs = fig.add_gridspec(3, 4, height_ratios=[1, 1, 0.4])
    
    # ============================================================================
    # STEP 1: SUBSTRATE PREPARATION
    # ============================================================================
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_title('STEP 1: SUBSTRATE PREPARATION', fontweight='bold', pad=15, fontsize=12)
    
    # Draw substrate
    substrate = Rectangle((1, 1), 8, 1.5, facecolor='tan', edgecolor='brown', linewidth=2)
    ax1.add_patch(substrate)
    
    # Add material text
    ax1.text(5, 1.75, 'Rogers RT/duroid 5880\nεr=2.2, tanδ=0.0009\nThickness: 0.787mm', 
             ha='center', va='center', fontweight='bold', fontsize=9,
             bbox=dict(boxstyle="round,pad=0.3", facecolor="wheat"))
    
    # Add cleaning illustration
    for i in range(5):
        ax1.add_patch(Circle((2 + i*1.5, 0.7), 0.15, facecolor='lightblue', alpha=0.6))
    ax1.text(5, 0.4, 'Cleaning & Surface\nPreparation', ha='center', va='center', 
             fontsize=8, fontweight='bold')
    
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 3)
    ax1.set_aspect('equal')
    ax1.axis('off')
    
    # ============================================================================
    # STEP 2: METAL DEPOSITION
    # ============================================================================
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_title('STEP 2: METAL DEPOSITION', fontweight='bold', pad=15, fontsize=12)
    
    # Draw substrate
    substrate = Rectangle((1, 1), 8, 1.5, facecolor='tan', edgecolor='brown', linewidth=2)
    ax2.add_patch(substrate)
    
    # Draw copper layer
    copper = Rectangle((1, 2.5), 8, 0.2, facecolor='gold', edgecolor='darkorange', linewidth=2)
    ax2.add_patch(copper)
    
    # Add deposition process illustration
    for i in range(8):
        y_pos = 3.2 + i*0.1
        ax2.arrow(5, 4.5, 0, -0.8, head_width=0.3, head_length=0.2, 
                 fc='red', ec='red', alpha=0.7)
    
    ax2.text(5, 4.7, 'Copper Deposition\nElectroplating / Sputtering', 
             ha='center', va='center', fontsize=8, fontweight='bold')
    ax2.text(5, 2.6, 'Copper Layer\n35 μm (1 oz)', ha='center', va='center', 
             fontweight='bold', fontsize=9,
             bbox=dict(boxstyle="round,pad=0.2", facecolor="lightyellow"))
    
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 5)
    ax2.set_aspect('equal')
    ax2.axis('off')
    
    # ============================================================================
    # STEP 3: PHOTORESIST APPLICATION
    # ============================================================================
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.set_title('STEP 3: PHOTORESIST APPLICATION', fontweight='bold', pad=15, fontsize=12)
    
    # Draw layers
    substrate = Rectangle((1, 1), 8, 1.5, facecolor='tan', edgecolor='brown', linewidth=2)
    copper = Rectangle((1, 2.5), 8, 0.2, facecolor='gold', edgecolor='darkorange', linewidth=2)
    photoresist = Rectangle((1, 2.7), 8, 0.3, facecolor='purple', alpha=0.6, edgecolor='purple', linewidth=2)
    
    ax3.add_patch(substrate)
    ax3.add_patch(copper)
    ax3.add_patch(photoresist)
    
    # Add spin coating illustration
    ax3.add_patch(Circle((5, 3.8), 0.8, facecolor='purple', alpha=0.3))
    ax3.text(5, 3.8, 'Spin Coating', ha='center', va='center', fontweight='bold', fontsize=9)
    
    ax3.text(5, 2.85, 'Photoresist Layer\nUV Sensitive Polymer', 
             ha='center', va='center', fontsize=8, fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.2", facecolor="lavender"))
    
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 5)
    ax3.set_aspect('equal')
    ax3.axis('off')
    
    # ============================================================================
    # STEP 4: UV EXPOSURE THROUGH MASK
    # ============================================================================
    ax4 = fig.add_subplot(gs[0, 3])
    ax4.set_title('STEP 4: UV EXPOSURE & PATTERNING', fontweight='bold', pad=15, fontsize=12)
    
    # Draw layers
    substrate = Rectangle((1, 1), 8, 1.5, facecolor='tan', edgecolor='brown', linewidth=2)
    copper = Rectangle((1, 2.5), 8, 0.2, facecolor='gold', edgecolor='darkorange', linewidth=2)
    photoresist = Rectangle((1, 2.7), 8, 0.3, facecolor='purple', alpha=0.6, edgecolor='purple', linewidth=2)
    
    ax4.add_patch(substrate)
    ax4.add_patch(copper)
    ax4.add_patch(photoresist)
    
    # Draw photomask with fractal pattern
    mask_x = [3, 7, 7, 3, 3]
    mask_y = [4.5, 4.5, 4.2, 4.2, 4.5]
    ax4.plot(mask_x, mask_y, 'k-', linewidth=3)
    
    # Draw fractal pattern on mask
    def draw_mask_pattern(ax, x, y, size, level):
        if level == 0:
            rect = Rectangle((x, y), size, size, facecolor='black', alpha=0.3)
            ax.add_patch(rect)
        else:
            new_size = size / 3
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 1:
                        rect = Rectangle((x + i*new_size, y + j*new_size), 
                                       new_size, new_size, facecolor='white', alpha=0.8)
                        ax.add_patch(rect)
                    else:
                        draw_mask_pattern(ax, x + i*new_size, y + j*new_size, new_size, level-1)
    
    draw_mask_pattern(ax4, 3.2, 4.25, 3.6, 2)
    
    # Add UV light
    for i in range(5):
        ax4.arrow(5, 5.2 + i*0.1, 0, -0.4, head_width=0.2, head_length=0.1, 
                 fc='blue', ec='blue', alpha=0.6)
    
    ax4.text(5, 5.5, 'UV Light Exposure\nThrough Photomask', 
             ha='center', va='center', fontsize=8, fontweight='bold')
    ax4.text(5, 3.8, 'Photomask with\nFractal Pattern', 
             ha='center', va='center', fontsize=8, fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.2", facecolor="lightgray"))
    
    ax4.set_xlim(0, 10)
    ax4.set_ylim(0, 6)
    ax4.set_aspect('equal')
    ax4.axis('off')
    
    # ============================================================================
    # STEP 5: DEVELOPING
    # ============================================================================
    ax5 = fig.add_subplot(gs[1, 0])
    ax5.set_title('STEP 5: DEVELOPING', fontweight='bold', pad=15, fontsize=12)
    
    # Draw developed structure
    substrate = Rectangle((1, 1), 8, 1.5, facecolor='tan', edgecolor='brown', linewidth=2)
    copper = Rectangle((1, 2.5), 8, 0.2, facecolor='gold', edgecolor='darkorange', linewidth=2)
    
    # Draw remaining photoresist pattern
    photoresist_pattern = Rectangle((3, 2.7), 4, 0.3, facecolor='purple', alpha=0.6, edgecolor='purple', linewidth=2)
    
    ax5.add_patch(substrate)
    ax5.add_patch(copper)
    ax5.add_patch(photoresist_pattern)
    
    # Add developer spray
    for i in range(8):
        x_pos = 1 + i
        ax5.plot([x_pos, x_pos + 0.5], [4, 3.2], 'b-', alpha=0.5)
    
    ax5.text(5, 4.2, 'Developer Solution\nRemoves Exposed Photoresist', 
             ha='center', va='center', fontsize=8, fontweight='bold')
    ax5.text(5, 2.85, 'Protected Areas\nPhotoresist Remains', 
             ha='center', va='center', fontsize=8, fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.2", facecolor="lavender"))
    
    ax5.set_xlim(0, 10)
    ax5.set_ylim(0, 5)
    ax5.set_aspect('equal')
    ax5.axis('off')
    
    # ============================================================================
    # STEP 6: ETCHING
    # ============================================================================
    ax6 = fig.add_subplot(gs[1, 1])
    ax6.set_title('STEP 6: ETCHING', fontweight='bold', pad=15, fontsize=12)
    
    # Draw etched structure
    substrate = Rectangle((1, 1), 8, 1.5, facecolor='tan', edgecolor='brown', linewidth=2)
    
    # Draw remaining copper pattern (fractal patch)
    copper_patch = Rectangle((3, 2.5), 4, 0.2, facecolor='gold', edgecolor='darkorange', linewidth=2)
    
    # Draw fractal pattern on copper
    def draw_copper_pattern(ax, x, y, size, level):
        if level == 0:
            # This area remains as copper
            pass
        else:
            new_size = size / 3
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 1:
                        # Remove center (etched away)
                        rect = Rectangle((x + i*new_size, y), new_size, 0.2, 
                                       facecolor='tan', edgecolor='brown', linewidth=1)
                        ax.add_patch(rect)
                    else:
                        draw_copper_pattern(ax, x + i*new_size, y, new_size, level-1)
    
    draw_copper_pattern(ax6, 3, 2.5, 4, 2)
    
    ax6.add_patch(substrate)
    ax6.add_patch(copper_patch)
    
    # Add etchant illustration
    for i in range(6):
        x_pos = 1 + i*1.5
        ax6.plot([x_pos, x_pos + 0.3], [4, 3], 'r-', alpha=0.6)
    
    ax6.text(5, 4.2, 'Chemical Etchant\nRemoves Exposed Copper', 
             ha='center', va='center', fontsize=8, fontweight='bold')
    ax6.text(5, 2.6, 'Fractal Copper Pattern\nFormed', 
             ha='center', va='center', fontsize=8, fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.2", facecolor="lightyellow"))
    
    ax6.set_xlim(0, 10)
    ax6.set_ylim(0, 5)
    ax6.set_aspect('equal')
    ax6.axis('off')
    
    # ============================================================================
    # STEP 7: PHOTORESIST STRIPPING
    # ============================================================================
    ax7 = fig.add_subplot(gs[1, 2])
    ax7.set_title('STEP 7: PHOTORESIST REMOVAL', fontweight='bold', pad=15, fontsize=12)
    
    # Draw final copper pattern
    substrate = Rectangle((1, 1), 8, 1.5, facecolor='tan', edgecolor='brown', linewidth=2)
    
    # Draw complete fractal patch
    copper_patch = Rectangle((3, 2.5), 4, 0.2, facecolor='gold', edgecolor='darkorange', linewidth=2)
    
    def draw_final_pattern(ax, x, y, size, level):
        if level == 0:
            # Solid copper
            pass
        else:
            new_size = size / 3
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 1:
                        # Etched area (substrate visible)
                        rect = Rectangle((x + i*new_size, y), new_size, 0.2, 
                                       facecolor='tan', edgecolor='brown', linewidth=1)
                        ax.add_patch(rect)
                    else:
                        draw_final_pattern(ax, x + i*new_size, y, new_size, level-1)
    
    draw_final_pattern(ax7, 3, 2.5, 4, 2)
    
    ax7.add_patch(substrate)
    ax7.add_patch(copper_patch)
    
    # Add stripper illustration
    for i in range(5):
        y_pos = 3.2 + i*0.1
        ax7.arrow(8.5, y_pos, -1, 0, head_width=0.1, head_length=0.2, 
                 fc='green', ec='green', alpha=0.6)
    
    ax7.text(8.7, 3.5, 'Photoresist\nStripper', 
             ha='center', va='center', fontsize=8, fontweight='bold')
    ax7.text(5, 2.6, 'Final Fractal Patch\nReady for Testing', 
             ha='center', va='center', fontsize=8, fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.2", facecolor="lightgreen"))
    
    ax7.set_xlim(0, 10)
    ax7.set_ylim(0, 5)
    ax7.set_aspect('equal')
    ax7.axis('off')
    
    # ============================================================================
    # STEP 8: FINAL STRUCTURE
    # ============================================================================
    ax8 = fig.add_subplot(gs[1, 3])
    ax8.set_title('STEP 8: FINAL ANTENNA STRUCTURE', fontweight='bold', pad=15, fontsize=12)
    
    # Draw complete antenna
    substrate = Rectangle((1, 1), 8, 1.5, facecolor='tan', edgecolor='brown', linewidth=2)
    ground_plane = Rectangle((1, 0.8), 8, 0.2, facecolor='darkgray', edgecolor='black', linewidth=2)
    
    # Draw fractal patch with feed line
    patch_width = 4
    patch_length = 3
    patch_x = 3
    patch_y = 2.5
    
    fractal_patch = Rectangle((patch_x, patch_y), patch_width, patch_length, 
                             facecolor='gold', edgecolor='darkorange', linewidth=2, alpha=0.8)
    
    # Draw fractal details
    def draw_final_fractal(ax, x, y, width, length, level):
        if level == 0:
            pass
        else:
            new_width = width / 3
            new_length = length / 3
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 1:
                        # Remove center
                        rect = Rectangle((x + i*new_width, y + j*new_length), 
                                       new_width, new_length, 
                                       facecolor='tan', edgecolor='brown', linewidth=1)
                        ax.add_patch(rect)
                    else:
                        draw_final_fractal(ax, x + i*new_width, y + j*new_length, 
                                         new_width, new_length, level-1)
    
    draw_final_fractal(ax8, patch_x, patch_y, patch_width, patch_length, 2)
    
    # Draw feed line
    feed_width = 0.5
    feed_x = patch_x + (patch_width - feed_width) / 2
    feed_line = Rectangle((feed_x, 1.2), feed_width, patch_y - 1.2, 
                         facecolor='gold', edgecolor='darkorange', linewidth=2)
    
    ax8.add_patch(ground_plane)
    ax8.add_patch(substrate)
    ax8.add_patch(feed_line)
    ax8.add_patch(fractal_patch)
    
    # Add labels
    ax8.text(5, 4.2, 'Microstrip Feed Line', ha='center', va='center', 
             fontsize=9, fontweight='bold', rotation=90)
    ax8.text(5, 0.4, 'Ground Plane', ha='center', va='center', 
             fontsize=9, fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.2", facecolor="lightgray"))
    ax8.text(5, 3.5, 'Fractal Patch\n3.8 × 2.9 mm', ha='center', va='center', 
             fontsize=9, fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.2", facecolor="lightyellow"))
    
    ax8.set_xlim(0, 10)
    ax8.set_ylim(0, 5)
    ax8.set_aspect('equal')
    ax8.axis('off')
    
    # ============================================================================
    # PROCESS SUMMARY
    # ============================================================================
    ax9 = fig.add_subplot(gs[2, :])
    ax9.axis('off')
    
    process_steps = [
        "1. SUBSTRATE PREPARATION: Clean Rogers 5880 substrate (εr=2.2, thickness=0.787mm)",
        "2. METAL DEPOSITION: Deposit 35μm copper layer using electroplating or sputtering",
        "3. PHOTORESIST: Apply UV-sensitive photoresist via spin coating",
        "4. UV EXPOSURE: Expose through photomask with fractal pattern",
        "5. DEVELOPING: Remove exposed photoresist with developer solution", 
        "6. ETCHING: Chemically etch exposed copper areas",
        "7. STRIPPING: Remove remaining photoresist to reveal copper pattern",
        "8. FINAL TESTING: Measure S-parameters and radiation patterns"
    ]
    
    # Create a nice process summary
    summary_text = "FABRICATION PROCESS SUMMARY:\n\n" + "\n".join(process_steps)
    
    ax9.text(0.02, 0.9, summary_text, transform=ax9.transAxes, fontsize=11,
            bbox=dict(boxstyle="round,pad=0.8", facecolor="lightblue", alpha=0.2),
            verticalalignment='top', fontweight='bold')
    
    # Add key parameters
    params_text = (
        "KEY FABRICATION PARAMETERS:\n"
        "• Substrate: Rogers RT/duroid 5880\n"
        "• Copper Thickness: 35 μm (1 oz)\n" 
        "• Feature Size: ~100 μm (fractal details)\n"
        "• Alignment Accuracy: ±10 μm\n"
        "• Etch Resolution: 25 μm\n"
        "• Surface Roughness: < 1 μm"
    )
    
    ax9.text(0.65, 0.9, params_text, transform=ax9.transAxes, fontsize=10,
            bbox=dict(boxstyle="round,pad=0.5", facecolor="lightgreen", alpha=0.2),
            verticalalignment='top', fontweight='bold')
    
    plt.tight_layout()
    plt.subplots_adjust(top=0.95, bottom=0.05, hspace=0.3, wspace=0.2)
    
    # Save the figure
    plt.savefig('microstrip_antenna_fabrication_process.png', dpi=300, bbox_inches='tight')
    plt.savefig('microstrip_antenna_fabrication_process.pdf', bbox_inches='tight')
    
    plt.show()

# Create additional detailed view of critical steps
def create_detailed_fabrication_view():
    """Create a detailed view of critical fabrication steps"""
    
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('CRITICAL FABRICATION STEPS - DETAILED VIEW', 
                 fontsize=18, fontweight='bold', y=0.98)
    
    # Detailed Step 1: Photomask Design
    ax1.set_title('PHOTOMASK DESIGN & PATTERN GENERATION', fontweight='bold', pad=15)
    
    # Draw photomask with detailed fractal pattern
    mask_border = Rectangle((1, 1), 8, 6, facecolor='lightgray', edgecolor='black', linewidth=3)
    ax1.add_patch(mask_border)
    
    def draw_detailed_mask(ax, x, y, size, level):
        if level == 0:
            # Opaque area
            rect = Rectangle((x, y), size, size, facecolor='black', alpha=0.8)
            ax.add_patch(rect)
        else:
            new_size = size / 3
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 1:
                        # Transparent area (will be etched)
                        rect = Rectangle((x + i*new_size, y + j*new_size), 
                                       new_size, new_size, facecolor='white', alpha=0.9)
                        ax.add_patch(rect)
                    else:
                        draw_detailed_mask(ax, x + i*new_size, y + j*new_size, new_size, level-1)
    
    draw_detailed_mask(ax1, 2, 2, 6, 3)
    
    ax1.text(5, 7.5, 'Chrome on Glass Photomask\nFractal Pattern: 3rd Iteration', 
             ha='center', va='center', fontweight='bold', fontsize=11)
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 9)
    ax1.set_aspect('equal')
    ax1.axis('off')
    
    # Detailed Step 2: Etching Process
    ax2.set_title('CHEMICAL ETCHING PROCESS', fontweight='bold', pad=15)
    
    # Draw etching mechanism
    substrate = Rectangle((2, 1), 6, 1, facecolor='tan', edgecolor='brown', linewidth=2)
    copper = Rectangle((2, 2), 6, 0.2, facecolor='gold', edgecolor='darkorange', linewidth=2)
    photoresist = Rectangle((3.5, 2.2), 3, 0.2, facecolor='purple', alpha=0.7, edgecolor='purple', linewidth=2)
    
    ax2.add_patch(substrate)
    ax2.add_patch(copper)
    ax2.add_patch(photoresist)
    
    # Show etching action
    for i in range(10):
        x_pos = 2 + i*0.6
        if x_pos < 3.5 or x_pos > 6.5:  # Only etch exposed areas
            ax2.arrow(x_pos, 3, 0, -0.5, head_width=0.1, head_length=0.1, 
                     fc='red', ec='red', alpha=0.6)
    
    ax2.text(5, 3.5, 'Ferric Chloride Etchant\nAttacks Exposed Copper', 
             ha='center', va='center', fontweight='bold', fontsize=10)
    ax2.text(5, 1.5, 'Protected by Photoresist', 
             ha='center', va='center', fontweight='bold', fontsize=9,
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lavender"))
    ax2.text(2.5, 2.1, 'Etched Away', 
             ha='center', va='center', fontweight='bold', fontsize=9,
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcoral"))
    
    ax2.set_xlim(1, 9)
    ax2.set_ylim(0, 4)
    ax2.set_aspect('equal')
    ax2.axis('off')
    
    # Detailed Step 3: Quality Control
    ax3.set_title('QUALITY CONTROL & INSPECTION', fontweight='bold', pad=15)
    
    # Draw microscope view
    microscope = Rectangle((1, 1), 8, 6, facecolor='black', edgecolor='blue', linewidth=3)
    ax3.add_patch(microscope)
    
    # Draw magnified fractal pattern
    def draw_magnified_pattern(ax, x, y, size, level):
        if level == 0:
            rect = Rectangle((x, y), size, size, facecolor='gold', edgecolor='orange', linewidth=1)
            ax.add_patch(rect)
        else:
            new_size = size / 3
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 1:
                        # Substrate visible
                        rect = Rectangle((x + i*new_size, y + j*new_size), 
                                       new_size, new_size, facecolor='tan', edgecolor='brown', linewidth=1)
                        ax.add_patch(rect)
                    else:
                        draw_magnified_pattern(ax, x + i*new_size, y + j*new_size, new_size, level-1)
    
    draw_magnified_pattern(ax3, 2, 2, 6, 3)
    
    # Add measurement annotations
    ax3.plot([3, 5], [1.5, 1.5], 'r-', linewidth=2)
    ax3.text(4, 1.3, '3.8 mm', ha='center', va='center', fontweight='bold', color='red')
    
    ax3.plot([1.5, 1.5], [3, 5], 'r-', linewidth=2)
    ax3.text(1.2, 4, '2.9 mm', ha='center', va='center', fontweight='bold', color='red', rotation=90)
    
    ax3.text(5, 7.5, 'Microscope Inspection\nCheck Feature Dimensions & Etch Quality', 
             ha='center', va='center', fontweight='bold', fontsize=11)
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 9)
    ax3.set_aspect('equal')
    ax3.axis('off')
    
    # Detailed Step 4: Testing Setup
    ax4.set_title('RF TESTING & CHARACTERIZATION', fontweight='bold', pad=15)
    
    # Draw antenna under test
    substrate = Rectangle((3, 2), 4, 1, facecolor='tan', edgecolor='brown', linewidth=2)
    patch = Rectangle((3.5, 3), 3, 0.5, facecolor='gold', edgecolor='darkorange', linewidth=2)
    
    ax4.add_patch(substrate)
    ax4.add_patch(patch)
    
    # Draw RF probes
    ax4.plot([2, 3.5], [3.25, 3.25], 'k-', linewidth=3)
    ax4.plot([6.5, 8], [3.25, 3.25], 'k-', linewidth=3)
    
    # Draw vector network analyzer
    vna = Rectangle((1, 5), 3, 1.5, facecolor='blue', alpha=0.3, edgecolor='darkblue', linewidth=2)
    ax4.add_patch(vna)
    ax4.text(2.5, 5.75, 'VNA', ha='center', va='center', fontweight='bold', fontsize=12, color='white')
    
    # Draw radiation pattern measurement
    angles = np.linspace(0, 2*np.pi, 100)
    radiation = 2 + 1.5 * np.abs(np.cos(2 * angles))  # Dipole-like pattern
    x_rad = 5 + radiation * np.cos(angles)
    y_rad = 5 + radiation * np.sin(angles)
    ax4.plot(x_rad, y_rad, 'g-', linewidth=2, alpha=0.7)
    
    ax4.text(5, 2, 'Antenna Under Test', ha='center', va='center', fontweight='bold', fontsize=10)
    ax4.text(5, 7, 'Radiation Pattern\nMeasurement', ha='center', va='center', fontweight='bold', fontsize=10)
    ax4.text(2.5, 4, 'RF Probe\nContacts', ha='center', va='center', fontweight='bold', fontsize=9)
    
    ax4.set_xlim(0, 10)
    ax4.set_ylim(0, 9)
    ax4.set_aspect('equal')
    ax4.axis('off')
    
    plt.tight_layout()
    plt.subplots_adjust(top=0.95)
    
    # Save detailed view
    plt.savefig('detailed_fabrication_steps.png', dpi=300, bbox_inches='tight')
    plt.savefig('detailed_fabrication_steps.pdf', bbox_inches='tight')
    
    plt.show()

# Run both diagrams
if __name__ == "__main__":
    print("Creating Microstrip Antenna Fabrication Process Diagrams...")
    create_fabrication_diagram()
    print("✓ Main fabrication diagram created!")
    
    create_detailed_fabrication_view()
    print("✓ Detailed fabrication steps diagram created!")
    print("✓ All files saved as PNG and PDF formats")
