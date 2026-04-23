# Numerical Python and Matplotlib
from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
   document.getElementById('output').innerHTML = " "


   platters = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
   sisig_sold = np.array([6, 7, 6, 5, 4, 2, 9])
   sample_graph = plt.plot(platters, sisig_sold)
   plt.show(sample_graph)

 
   plt.title("Sisig Sold")  # adding the graph title
   plt.xlabel("Days")  # adding the x label
   plt.ylabel("Number of Sisig")  # adding the y label