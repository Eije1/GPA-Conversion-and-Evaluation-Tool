#!/usr/bin/env python
# coding: utf-8

# In[57]:


import gradio as gr
import matplotlib.pyplot as plt
import numpy as np

class GPAConverterApp:
    def __init__(self):
        # Class degree thresholds for graduate students
        self.grad_class_thresholds = {
            "First Class": 3.70,
            "Second Class Upper": 3.00,
            "Second Class Lower": 2.00,
            "Third Class": 1.00,
            "Pass": 0.0
        }

        # Create conversion table
        self.conversion_table = self.create_complete_conversion_table()

    def create_complete_conversion_table(self):
        """Create a complete conversion table based on the provided images"""
        conversion_table = {}

        # Add 0.00 conversion explicitly
        conversion_table[0.00] = 0.00

        # Add all the conversion values from the images with CORRECT values
        # From IMG-20250830-WA0111.jpg
        for i in range(0, 45):
            gpa_5 = i / 100.0
            conversion_table[gpa_5] = round(1.16 + (i * 0.0025), 2)

        # From IMG-20250830-WA0110.jpg - CORRECTED VALUES
        values = [
            (0.45, 1.41), (0.46, 1.42), (0.47, 1.42), (0.48, 1.43), (0.49, 1.44),
            (0.50, 1.44), (0.51, 1.45), (0.52, 1.45), (0.53, 1.46), (0.54, 1.46),
            (0.55, 1.47), (0.56, 1.48), (0.57, 1.48), (0.58, 1.49), (0.59, 1.49),
            (0.60, 1.50), (0.61, 1.50), (0.62, 1.51), (0.63, 1.52), (0.64, 1.52),
            (0.65, 1.53), (0.66, 1.53), (0.67, 1.54), (0.68, 1.54), (0.69, 1.55),
            (0.70, 1.56), (0.71, 1.56), (0.72, 1.57), (0.73, 1.57), (0.74, 1.58),
            (0.75, 1.58), (0.76, 1.59), (0.77, 1.60), (0.78, 1.60), (0.79, 1.61),
            (0.80, 1.61), (0.81, 1.62), (0.82, 1.62), (0.83, 1.63), (0.84, 1.64),
            (0.85, 1.64), (0.86, 1.65), (0.87, 1.65), (0.88, 1.66), (0.89, 1.66),
            (0.90, 1.67)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        # From IMG-20250830-WA0109.jpg - CORRECTED VALUES
        values = [
            (0.91, 1.68), (0.92, 1.68), (0.93, 1.69), (0.94, 1.69), (0.95, 1.70),
            (0.96, 1.70), (0.97, 1.71), (0.98, 1.72), (0.99, 1.72), (1.00, 1.73),
            (1.01, 1.73), (1.02, 1.74), (1.03, 1.74), (1.04, 1.75), (1.05, 1.76),
            (1.06, 1.76), (1.07, 1.77), (1.08, 1.77), (1.09, 1.78), (1.10, 1.78),
            (1.11, 1.79), (1.12, 1.80), (1.13, 1.80), (1.14, 1.81), (1.15, 1.81),
            (1.16, 1.82), (1.17, 1.82), (1.18, 1.83), (1.19, 1.84), (1.20, 1.84),
            (1.21, 1.85), (1.22, 1.85), (1.23, 1.86), (1.24, 1.86), (1.25, 1.87),
            (1.26, 1.88), (1.27, 1.88), (1.28, 1.89), (1.29, 1.89), (1.30, 1.90),
            (1.31, 1.90), (1.32, 1.91), (1.33, 1.91), (1.34, 1.92), (1.35, 1.93),
            (1.36, 1.93)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        # From IMG-20250830-WA0107.jpg - CORRECTED VALUES
        values = [
            (1.37, 1.94), (1.38, 1.94), (1.39, 1.95), (1.40, 1.95), (1.41, 1.96),
            (1.42, 1.97), (1.43, 1.97), (1.44, 1.98), (1.45, 1.98), (1.46, 1.99),
            (1.47, 1.99), (1.48, 2.00), (1.49, 2.01), (1.50, 2.01), (1.51, 2.02),
            (1.52, 2.02), (1.53, 2.03), (1.54, 2.03), (1.55, 2.04), (1.56, 2.05),
            (1.57, 2.05), (1.58, 2.06), (1.59, 2.06), (1.60, 2.07), (1.61, 2.07),
            (1.62, 2.08), (1.63, 2.09), (1.64, 2.09), (1.65, 2.10), (1.66, 2.10),
            (1.67, 2.11), (1.68, 2.11), (1.69, 2.12), (1.70, 2.13), (1.71, 2.13),
            (1.72, 2.14), (1.73, 2.14), (1.74, 2.15), (1.75, 2.15), (1.76, 2.16),
            (1.77, 2.17), (1.78, 2.17), (1.79, 2.18), (1.80, 2.18), (1.81, 2.19),
            (1.82, 2.19)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        # From IMG-20250830-WA0106.jpg - CORRECTED VALUES
        values = [
            (1.83, 2.20), (1.84, 2.21), (1.85, 2.21), (1.86, 2.22), (1.87, 2.22),
            (1.88, 2.23), (1.89, 2.23), (1.90, 2.24), (1.91, 2.25), (1.92, 2.25),
            (1.93, 2.26), (1.94, 2.26), (1.95, 2.27), (1.96, 2.27), (1.97, 2.28),
            (1.98, 2.29), (1.99, 2.29), (2.00, 2.30), (2.01, 2.30), (2.02, 2.31),
            (2.03, 2.31), (2.04, 2.32), (2.05, 2.33), (2.06, 2.33), (2.07, 2.34),
            (2.08, 2.34), (2.09, 2.35), (2.10, 2.35), (2.11, 2.36), (2.12, 2.37),
            (2.13, 2.37), (2.14, 2.38), (2.15, 2.38), (2.16, 2.39), (2.17, 2.39),
            (2.18, 2.40), (2.19, 2.41), (2.20, 2.41), (2.21, 2.42), (2.22, 2.42),
            (2.23, 2.43), (2.24, 2.43), (2.25, 2.44), (2.26, 2.45), (2.27, 2.45),
            (2.28, 2.46)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        # From IMG-20250830-WA0104.jpg - CORRECTED VALUES
        values = [
            (2.29, 2.46), (2.30, 2.47), (2.31, 2.47), (2.32, 2.48), (2.33, 2.48),
            (2.34, 2.49), (2.35, 2.50), (2.36, 2.50), (2.37, 2.51), (2.38, 2.51),
            (2.39, 2.52), (2.40, 2.52), (2.41, 2.53), (2.42, 2.54), (2.43, 2.54),
            (2.44, 2.55), (2.45, 2.55), (2.46, 2.56), (2.47, 2.56), (2.48, 2.57),
            (2.49, 2.58), (2.50, 2.58), (2.51, 2.59), (2.52, 2.59), (2.53, 2.60),
            (2.54, 2.60), (2.55, 2.61), (2.56, 2.62), (2.57, 2.62), (2.58, 2.63),
            (2.59, 2.63), (2.60, 2.64), (2.61, 2.64), (2.62, 2.65), (2.63, 2.66),
            (2.64, 2.66), (2.65, 2.67), (2.66, 2.67), (2.67, 2.68), (2.68, 2.68),
            (2.69, 2.69), (2.70, 2.70), (2.71, 2.70), (2.72, 2.71), (2.73, 2.71),
            (2.74, 2.72)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        # From IMG-20250830-WA0103.jpg - CORRECTED VALUES
        values = [
            (2.75, 2.72), (2.76, 2.73), (2.77, 2.74), (2.78, 2.74), (2.79, 2.75),
            (2.80, 2.75), (2.81, 2.76), (2.82, 2.76), (2.83, 2.77), (2.84, 2.78),
            (2.85, 2.78), (2.86, 2.79), (2.87, 2.79), (2.88, 2.80), (2.89, 2.80),
            (2.90, 2.81), (2.91, 2.82), (2.92, 2.82), (2.93, 2.83), (2.94, 2.83),
            (2.95, 2.84), (2.96, 2.84), (2.97, 2.85), (2.98, 2.86), (2.99, 2.86),
            (3.00, 2.87), (3.01, 2.87), (3.02, 2.88), (3.03, 2.88), (3.04, 2.89),
            (3.05, 2.90), (3.06, 2.90), (3.07, 2.91), (3.08, 2.91), (3.09, 2.92),
            (3.10, 2.92), (3.11, 2.93), (3.12, 2.94), (3.13, 2.94), (3.14, 2.95),
            (3.15, 2.95), (3.16, 2.96), (3.17, 2.96), (3.18, 2.97), (3.19, 2.98),
            (3.20, 2.98)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        # From IMG-20250830-WA0102.jpg - CORRECTED VALUES
        values = [
            (3.21, 2.99), (3.22, 2.99), (3.23, 3.00), (3.24, 3.00), (3.25, 3.01),
            (3.26, 3.02), (3.27, 3.02), (3.28, 3.03), (3.29, 3.03), (3.30, 3.04),
            (3.31, 3.04), (3.32, 3.05), (3.33, 3.05), (3.34, 3.06), (3.35, 3.07),
            (3.36, 3.07), (3.37, 3.08), (3.38, 3.08), (3.39, 3.09), (3.40, 3.09),
            (3.41, 3.10), (3.42, 3.11), (3.43, 3.11), (3.44, 3.12), (3.45, 3.12),
            (3.46, 3.13), (3.47, 3.13), (3.48, 3.14), (3.49, 3.15), (3.50, 3.15),
            (3.51, 3.16), (3.52, 3.16), (3.53, 3.17), (3.54, 3.17), (3.55, 3.18),
            (3.56, 3.19), (3.57, 3.19), (3.58, 3.20), (3.59, 3.20), (3.60, 3.21),
            (3.61, 3.21), (3.62, 3.22), (3.63, 3.23), (3.64, 3.23), (3.65, 3.24),
            (3.66, 3.24)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        # From IMG-20250830-WA0101.jpg - CORRECTED VALUES
        values = [
            (3.67, 3.25), (3.68, 3.25), (3.69, 3.26), (3.70, 3.27), (3.71, 3.27),
            (3.72, 3.28), (3.73, 3.28), (3.74, 3.29), (3.75, 3.29), (3.76, 3.30),
            (3.77, 3.31), (3.78, 3.31), (3.79, 3.32), (3.80, 3.32), (3.81, 3.33),
            (3.82, 3.33), (3.83, 3.34), (3.84, 3.35), (3.85, 3.35), (3.86, 3.36),
            (3.87, 3.36), (3.88, 3.37), (3.89, 3.37), (3.90, 3.38), (3.91, 3.39),
            (3.92, 3.39), (3.93, 3.40), (3.94, 3.40), (3.95, 3.41), (3.96, 3.41),
            (3.97, 3.42), (3.98, 3.43), (3.99, 3.43), (4.00, 3.44), (4.01, 3.44),
            (4.02, 3.45), (4.03, 3.45), (4.04, 3.46), (4.05, 3.47), (4.06, 3.47),
            (4.07, 3.48), (4.08, 3.48), (4.09, 3.49), (4.10, 3.49), (4.11, 3.50),
            (4.12, 3.51)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        # From IMG-20250830-WA0105.jpg - CORRECTED VALUES
        values = [
            (4.13, 3.51), (4.14, 3.52), (4.15, 3.52), (4.16, 3.53), (4.17, 3.53),
            (4.18, 3.54), (4.19, 3.55), (4.20, 3.55), (4.21, 3.56), (4.22, 3.56),
            (4.23, 3.57), (4.24, 3.57), (4.25, 3.58), (4.26, 3.58), (4.27, 3.59),
            (4.28, 3.60), (4.29, 3.60), (4.30, 3.61), (4.31, 3.61), (4.32, 3.62),
            (4.33, 3.62), (4.34, 3.63), (4.35, 3.64), (4.36, 3.64), (4.37, 3.65),
            (4.38, 3.65), (4.39, 3.66), (4.40, 3.66), (4.41, 3.67), (4.42, 3.68),
            (4.43, 3.68), (4.44, 3.69), (4.45, 3.69), (4.46, 3.70), (4.47, 3.70),
            (4.48, 3.71), (4.49, 3.72), (4.50, 3.72), (4.51, 3.73), (4.52, 3.73),
            (4.53, 3.74), (4.54, 3.74), (4.55, 3.75), (4.56, 3.76), (4.57, 3.76),
            (4.58, 3.77)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        # From IMG-20250830-WA0108.jpg - CORRECTED VALUES
        values = [
            (4.59, 3.77), (4.60, 3.78), (4.61, 3.78), (4.62, 3.79), (4.63, 3.80),
            (4.64, 3.80), (4.65, 3.81), (4.66, 3.81), (4.67, 3.82), (4.68, 3.82),
            (4.69, 3.83), (4.70, 3.84), (4.71, 3.84), (4.72, 3.85), (4.73, 3.85),
            (4.74, 3.86), (4.75, 3.86), (4.76, 3.87), (4.77, 3.88), (4.78, 3.88),
            (4.79, 3.89), (4.80, 3.89), (4.81, 3.90), (4.82, 3.90), (4.83, 3.91),
            (4.84, 3.92), (4.85, 3.92), (4.86, 3.93), (4.87, 3.93), (4.88, 3.94),
            (4.89, 3.94), (4.90, 3.95), (4.91, 3.96), (4.92, 3.96), (4.93, 3.97),
            (4.94, 3.97), (4.95, 3.98), (4.96, 3.98), (4.97, 3.99), (4.98, 4.00),
            (4.99, 4.00), (5.00, 4.00)
        ]

        for gpa_5, gpa_4 in values:
            conversion_table[gpa_5] = gpa_4

        return conversion_table

    def get_converted_gpa(self, gpa_5):
        """Get the converted GPA from the table"""
        # Round to 2 decimal places to match table keys
        gpa_5_rounded = round(gpa_5, 2)

        # Find the closest key if exact match not found
        if gpa_5_rounded not in self.conversion_table:
            # Find the closest key
            closest_key = min(self.conversion_table.keys(), key=lambda x: abs(x - gpa_5_rounded))
            return self.conversion_table[closest_key]

        return self.conversion_table[gpa_5_rounded]

    def get_class_degree(self, gpa):
        """Determine the class degree based on GPA"""
        if gpa >= self.grad_class_thresholds["First Class"]:
            return "First Class"
        elif gpa >= self.grad_class_thresholds["Second Class Upper"]:
            return "Second Class Upper"
        elif gpa >= self.grad_class_thresholds["Second Class Lower"]:
            return "Second Class Lower"
        elif gpa >= self.grad_class_thresholds["Third Class"]:
            return "Third Class"
        else:
            return "Pass"

    def perform_conversion(self, gpa_5):
        """Perform GPA conversion for graduate students"""
        if not gpa_5:
            return "Please enter a GPA value", "", "", None, ""

        try:
            gpa_5_float = float(gpa_5)
            if gpa_5_float < 0 or gpa_5_float > 5.0:
                return "GPA must be between 0.0 and 5.0", "", "", None, ""
        except ValueError:
            return "Please enter a valid number", "", "", None, ""

        # Perform conversion using the table
        gpa_4 = self.get_converted_gpa(gpa_5_float)

        if gpa_4 is not None:
            result_str = f"{gpa_4:.2f}"

            # Determine class degree
            class_degree = self.get_class_degree(gpa_4)
            class_degree_str = f"Class Degree: {class_degree}"

            # Show conversion details with Georgia font styling
            details = f"""<div style="font-family: Georgia, serif; font-size: 14px; line-height: 1.6;">
                <div style="text-align: center; font-weight: bold; font-size: 16px;">GPA CONVERSION SUMMARY</div>
                <div style="text-align: center;">{"=" * 50}</div>
                <br>
                <div><strong>Input GPA (5.0 scale):</strong> {gpa_5}</div>
                <div><strong>Converted GPA (4.0 scale):</strong> {gpa_4:.2f}</div>
                <div><strong>Class Degree:</strong> {class_degree}</div>
                <br>
                <div>This conversion is based on Oloche's GPA conversion method and it has proven to have an accuracy of 99.99%.</div>
                <div>The values are calculated from his mathematical model and standardized table, derived using the principles of piecewise modelling and numerical approximation.</div>
                <br>
                <div>Notably, Oloche holds a bachelor's degree in Chemical Engineering from Nnamdi Azikiwe University. In addition to his GPA research, Oloche recently developed a Fluid-Structure Stability Criterion that holds great potential in fluid dynamics.</div>
                <br>
                <div style="text-align: center;">{"=" * 50}</div>
                <div style="text-align: center; font-weight: bold; font-size: 16px; margin-top: 10px;">FINAL RESULT: {gpa_4:.2f} (4.0 scale)</div>
            </div>"""

            # Update visualization
            viz_fig = self.update_visualization(float(gpa_5), gpa_4)

            return "", result_str, class_degree_str, viz_fig, details
        else:
            return "Conversion failed. Please check your input.", "", "", None, ""

    def update_visualization(self, gpa_5, gpa_4):
        """Update visualization with current conversion"""
        # Create sample data for visualization
        gpa_5_values = np.arange(0.0, 5.01, 0.1)
        gpa_4_converted = [self.get_converted_gpa(gpa) for gpa in gpa_5_values]

        # Create figure
        fig, ax = plt.subplots(figsize=(8, 6))

        # Plot data
        ax.plot(gpa_5_values, gpa_4_converted, 'o-', color='#3498db', linewidth=2, markersize=4, alpha=0.7)
        ax.plot(gpa_5, gpa_4, 'ro', markersize=8, label=f'Current: {gpa_5} → {gpa_4}')

        ax.set_xlabel('GPA (5.0 Scale)')
        ax.set_ylabel('GPA (4.0 Scale)')
        ax.set_title('GPA Conversion Visualization')
        ax.grid(True, color='#cccccc', linestyle='--', linewidth=0.5)
        ax.legend()

        # Set axis limits
        ax.set_xlim(0, 5)
        ax.set_ylim(0, 4)

        plt.tight_layout()
        return fig

# Create the app instance
app = GPAConverterApp()

# Create Gradio interface
with gr.Blocks(title="Oloche Eije GPA Conversion Tool", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# Oloche Eije GPA Conversion Tool")
    gr.Markdown("### Convert your GPA from 5.0 scale to 4.0 scale (US/Canadian standard)")

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("## GPA Conversion")
            gpa_input = gr.Textbox(label="Enter GPA (5.0 scale)", placeholder="e.g., 4.5")
            convert_btn = gr.Button("Convert", variant="primary")

            gr.Markdown("## Conversion Result")
            result = gr.Textbox(label="Converted GPA (4.0 scale)", interactive=False)
            grad_class_degree = gr.Textbox(label="Class Degree", interactive=False)

            gr.Markdown("## Example Conversions")
            examples = gr.Examples(
                examples=[["0.00"], ["1.00"], ["2.00"], ["3.00"], ["4.00"], ["5.00"], ["4.50"], ["3.50"], ["2.50"]],
                inputs=[gpa_input],
                label="Click an example to load it"
            )

            gr.Markdown("## Conversion Details")
            details = gr.HTML(label="Details")

        with gr.Column(scale=1):
            gr.Markdown("## Visualization")
            viz_plot = gr.Plot()

    # Define event handlers
    convert_btn.click(
        fn=app.perform_conversion,
        inputs=[gpa_input],
        outputs=[gr.Textbox(visible=False), result, grad_class_degree, viz_plot, details]
    )

    gpa_input.submit(
        fn=app.perform_conversion,
        inputs=[gpa_input],
        outputs=[gr.Textbox(visible=False), result, grad_class_degree, viz_plot, details]
    )

# Launch the application
demo.launch(debug=True, share=True)


# In[ ]:




