import pandas as pd
import numpy as np
import os

print("--- SCRIPT STARTING ---")

class ManufacturingFramework:
    def __init__(self, filename):
        # Professional pathing pointing to the data folder
        self.file_path = os.path.join('data', filename)
        self.raw_data = None
        self.processed_data = None

    def ingest_data(self):
        """Task 1: Load and Validate (Data Integrity)"""
        print(f"Checking path: {os.path.abspath(self.file_path)}")
        
        if not os.path.exists(self.file_path):
            print("ERROR: CSV file not found in the /data folder!")
            if os.path.exists('data'):
                print(f"Files actually in /data: {os.listdir('data')}")
            return

        try:
            self.raw_data = pd.read_csv(self.file_path)
            print(f"SUCCESS: Loaded {len(self.raw_data)} rows.")
        except Exception as e:
            print(f"ERROR reading CSV: {e}")

    def apply_unique_filter(self):
        """Task 2: Unique Data Slice (Using Case-Sensitive Column Names)"""
        if self.raw_data is not None:
            try:
                # Slicing out Machine IDs 1-5 to keep your statistical results unique
                self.processed_data = self.raw_data[self.raw_data['machine_id'].isin([1, 2, 3, 4, 5])].copy()
                print(f"FILTER APPLIED: Using Machine IDs 1-5. Rows remaining: {len(self.processed_data)}")
            except KeyError:
                print("ERROR: 'machine_id' column not found.")

    def run_outlier_engine(self):
        """Task 3: Full Descriptive Statistics & Anomaly Engine"""
        if self.processed_data is not None:
            vib_data = self.processed_data['vibration'].values
            
            # 1. Descriptive Statistics
            mean_vib = np.mean(vib_data)
            median_vib = np.median(vib_data)
            std_vib = np.std(vib_data)
            variance_vib = np.var(vib_data) # Math Variance
            
            # 2. Distribution Analysis (Spread & Shape)
            # We use pandas built-in functions for shape metrics
            skew_vib = self.processed_data['vibration'].skew()
            kurt_vib = self.processed_data['vibration'].kurt()
            
            # 3. Outlier Boundary
            threshold = mean_vib + (3 * std_vib)
            self.processed_data['is_outlier'] = self.processed_data['vibration'] > threshold
            outlier_count = self.processed_data['is_outlier'].sum()
            
            # PRINTING EVERYTHING FOR YOUR PAPER'S SECTION VI
            print("--- COMPLETE ENGINEERING METRICS REPORT ---")
            print(f"[Descriptive Statistics]")
            print(f"  Mean Vibration:     {mean_vib:.2f}")
            print(f"  Median Vibration:   {median_vib:.2f}")
            print(f"  Std Deviation:      {std_vib:.2f}")
            print(f"  Variance:           {variance_vib:.2f}")
            print(f"\n[Distribution Analysis]")
            print(f"  Skewness:           {skew_vib:.2f} (Target: Near 0 for normal distribution)")
            print(f"  Kurtosis:           {kurt_vib:.2f}")
            print(f"  Outliers Detected:  {outlier_count} points exceeding 3-Sigma boundary ({threshold:.2f})")
            print("-------------------------------------------")

    def generate_visuals(self):
        """Task 4: Automated Engineering Visualization Suite (3 Static + 1 Animation)"""
        
        import matplotlib.pyplot as plt
        import seaborn as sns
        import plotly.express as px
        
        # Automatically build the output directory if it doesn't exist
        os.makedirs('outputs', exist_ok=True)
        print("--- Generating Static Plots (Matplotlib/Seaborn) ---")

        # Re-calculating baseline metrics for chart references
        mean_vib = np.mean(self.processed_data['vibration'].values)
        std_vib = np.std(self.processed_data['vibration'].values)
        threshold = mean_vib + (3 * std_vib)

        # STATIC PLOT 1: Process Control Chart (Vibration over Time)
        plt.figure(figsize=(10, 5))
        sample_data = self.processed_data.head(1000).reset_index()
        
        plt.plot(sample_data['timestamp'], sample_data['vibration'], label='Vibration Level', color='blue', alpha=0.6)
        plt.axhline(y=threshold, color='red', linestyle='--', linewidth=2, label=f'3-Sigma Limit ({threshold:.2f})')
        
        plt.title('Plot 1: Process Control Framework (Outlier Detection)')
        plt.xlabel('Sample Index (Time Timeline)')
        plt.ylabel('Vibration Units')
        plt.legend()
        plt.tight_layout()
        plt.savefig(os.path.join('outputs', 'static_control_chart.png'), dpi=300)
        plt.close()
        print("Saved: static_control_chart.png")

        # STATIC PLOT 2: Process Variance Histogram (Distribution)
        plt.figure(figsize=(10, 5))
        sns.histplot(self.processed_data['vibration'], kde=True, color='purple', bins=50)
        
        plt.axvline(x=mean_vib, color='green', linestyle='-', linewidth=2, label=f'Mean ({mean_vib:.2f})')
        plt.axvline(x=threshold, color='red', linestyle='--', linewidth=2, label=f'Outlier Boundary ({threshold:.2f})')
        
        plt.title('Plot 2: Statistical Process Variance & Outlier Distribution')
        plt.xlabel('Vibration Level')
        plt.ylabel('Frequency')
        plt.legend()
        plt.tight_layout()
        plt.savefig(os.path.join('outputs', 'static_distribution_histogram.png'), dpi=300)
        plt.close()
        print("Saved: static_distribution_histogram.png")

        # STATIC PLOT 3: Multi-Sensor Correlation Heatmap
        plt.figure(figsize=(8, 6))
        sensor_columns = ['temperature', 'vibration', 'humidity', 'pressure', 'energy_consumption']
        correlation_matrix = self.processed_data[sensor_columns].corr()
        
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
        plt.title('Plot 3: Multi-Sensor Operational Correlation Matrix')
        plt.tight_layout()
        plt.savefig(os.path.join('outputs', 'static_correlation_heatmap.png'), dpi=300)
        plt.close()
        print("Saved: static_correlation_heatmap.png")

        # 2 INTERACTIVE ANIMATIONS (Plotly)
        print("--- Generating Interactive Animations ---")
        
        # Sampling data to keep HTML file sizes light and fast
        anim_sample = self.processed_data.head(1000).copy()
        anim_sample['step'] = range(len(anim_sample))

        # ANIMATION 1: 3D Process State Space
        fig_3d = px.scatter_3d(
            anim_sample.head(500), # Using 500 points for smooth rendering
            x='temperature', 
            y='vibration', 
            z='pressure',
            color='is_outlier',
            color_discrete_map={True: 'red', False: 'blue'},
            title="Animation 1: 3D Dynamic Outlier Stream Space",
            animation_frame='step'
        )
        fig_3d.write_html(os.path.join('outputs', 'animated_3d_space.html'))
        print("Saved: animated_3d_space.html")

        # ANIMATION 2: Distribution Shift Across Machines
        # Sort data by machine_id so the animation sequences correctly
        distribution_sample = self.processed_data.sample(n=5000, random_state=42).sort_values('machine_id')
        
        fig_dist = px.histogram(
            distribution_sample,
            x="vibration",
            color="machine_status",
            marginal="box", # Adds a box plot summary layout on top
            animation_frame="machine_id", # Animates across machines 1 through 5
            title="Animation 2: Dynamic Variance Distribution Shift across Machines",
            range_x=[distribution_sample['vibration'].min(), distribution_sample['vibration'].max()],
            barmode="overlay"
        )
        fig_dist.write_html(os.path.join('outputs', 'animated_distribution_shift.html'))
        print("Saved: animated_distribution_shift.html")


if __name__ == "__main__":
    print("--- EXECUTION BLOCK STARTING ---")
    engine = ManufacturingFramework('smart_manufacturing_data.csv')
    engine.ingest_data()
    engine.apply_unique_filter()
    engine.run_outlier_engine()
    engine.generate_visuals() 
    print("--- SCRIPT FINISHED ---")