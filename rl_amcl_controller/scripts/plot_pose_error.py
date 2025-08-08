import matplotlib.pyplot as plt
import csv

pose_errors = []

with open('pose_error_log.csv', newline='') as csvfile:
    reader = csv.reader(csvfile)
    next(reader)  # skip header
    for row in reader:
        pose_errors.append(float(row[1]))

plt.plot(pose_errors)
plt.title("Pose Error Over Time")
plt.xlabel("Timestep")
plt.ylabel("Pose Error (m)")
plt.grid(True)
plt.savefig("pose_error_plot.png")
plt.show()
