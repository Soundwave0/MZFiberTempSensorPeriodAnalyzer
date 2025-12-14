import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import re
import os
#200-500 , 800-1100
def count_periods(filename,channel,sec_start,sec_end,plot = True):
    if not os.path.exists(filename):
        print(f"File {filename} not found!")
        return

    # Read the whole file
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    data_rows = []
    for line in lines:
        if re.match(r'^\d+\t\d+\t\d+', line.strip()):
            data_rows.append(line.strip().split())

    data = np.array(data_rows, dtype=int)
    ch1 = data[:, channel].astype(float)

    signal = ch1 - np.mean(ch1)
    index_start = sec_start*50
    index_end = sec_end*50
    signal = signal[index_start:index_end]

    upward_crossings = np.sum((signal[:-1] < 0) & (signal[1:] >= 0))
    periods = upward_crossings

    time_seconds = np.arange(len(signal)) * 0.02
    if plot == True:
        print("="*60)
        print(f"File           : {filename}")
        print(f"Samples        : {len(signal):,}")
        print(f"Duration       : {time_seconds[-1]:.1f} seconds (~{time_seconds[-1]/60:.1f} min)")
        print(f"Upward crossings : {upward_crossings}")
        print(f"Number of complete periods: {periods}")
        print("="*60)

        plt.figure(figsize=(14, 6))
        plt.plot(time_seconds[:], signal[:], 'b-', linewidth=0.8)  # first minute or so
        plt.axhline(0, color='black', linestyle='--', alpha=0.6)
        plt.title(f"data.txt →  complete periods detected", fontsize=16)
        plt.xlabel("Time [s]")
        plt.ylabel("CH1 (DC-removed)")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig("periods_plot.png", dpi=300, bbox_inches='tight')
        plt.close()

    return periods

if __name__ == '__main__':
    count_periods(filename = 'iad.txt',channel=1,sec_start =0,sec_end=60, plot = True)