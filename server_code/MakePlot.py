import anvil.server
import anvil.mpl_util

import pandas as pd
#from .Data import df


@anvil.server.callable
def make_plot():
  import matplotlib.pyplot as plt
  import numpy as np

  fig, ax = plt.subplots()

  years = df['year']
  x = np.arange(len(years))

  """
  # Must manually calculate the x-positions of the bars
  width = 0.2
  ax.bar(x - 3*width/2, df['conservative'], width, label='Conservative', color='#0343df')
  ax.bar(x - width/2, df['labour'], width, label='Labour', color='#e50000')
  ax.bar(x + width/2, df['liberal'], width, label='Liberal', color='#ffff14')
  ax.bar(x + 3*width/2, df['others'], width, label='Others', color='#929591')

  # Notice that features like labels and titles are added in separate steps
  ax.set_ylabel('Seats')
  ax.set_title('UK election results')

  ax.set_xticks(x)    # This ensures we have one tick per year, otherwise we get fewer
  ax.set_xticklabels(years.astype(str).values, rotation='vertical')

  ax.legend(loc="lower right")

  # Here's the extra line plot
  ax.plot(x, df['conservative'] - df['labour'], label='Conservative lead over Labour', color='black', linestyle='dashed')
  ax.grid(color='#cccccc')
  ax.set_axisbelow(True)
  ax.set_ylim([-500, 500]) """
  
  fig.tight_layout(pad=1)
  
  return anvil.mpl_util.plot_image()
