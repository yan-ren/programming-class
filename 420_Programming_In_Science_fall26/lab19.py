import matplotlib.pyplot as plt
import pandas as pd

# exercise 1
df = pd.read_csv('abalone.csv')
# fig, axes = plt.subplots(2, 2, figsize=(8, 6))
#
# MEASUREMENTS = (
#     ('length_mm', 'red'),
#     ('diameter_mm', 'green'),
#     ('height_mm', 'blue'),
#     ('shell_weight_gm', 'violet')
# )
#
# for ax, (column, color) in zip(axes.flat, MEASUREMENTS):
#     values = df[column]
#     z_scores = (values - values.mean()) / values.std()
#     keep = z_scores.abs() < 3
#
#     # name, unit = column.rsplit('_', 1)
#     # label = name + ' ' + unit
#     label = column
#     ax.scatter(values[keep], df.loc[keep, 'rings'], color=color, s=2)
#     ax.set_xlabel(label)
#     ax.set_ylabel("No. of growth rings")
#
# fig.tight_layout()
# plt.show()

# exercise 2
# groups = df.groupby('sex')
#
# f = open('report.txt', 'w')
# f.write('sex count length height weight rings\n')
#
# for sex in ('M', 'F', 'I'):
#     rows = groups.get_group(sex)
#     count = len(rows)
#     length = rows['length_mm'].mean()
#     height = rows['height_mm'].mean()
#     weight = rows['whole_weight_gm'].mean()
#     rings = rows['rings'].mean()
#
#     f.write(f'{sex:<3} {count:>5d} {length:>6.1f} {height:>6.1f} {weight:>6.1f} {rings:>5.1f}\n')
#
# f.close()

# exercise 3
fig, axes = plt.subplots(2, 2, figsize=(8, 6))

MEASUREMENTS = (
    'length_mm', 'diameter_mm', 'height_mm', 'shell_weight_gm',
)

for ax, column in zip(axes.flat, MEASUREMENTS):
    values = df[column]
    z_scores = (values - values.mean()) / values.std()
    keep = z_scores.abs() < 3

    name, unit = column.rsplit('_', 1)
    label = name + ' ' + unit

    values[keep].hist(ax=ax, bins=10)
    ax.set_xlabel(label)

fig.tight_layout()
plt.show()