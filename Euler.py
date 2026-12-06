'''EulerMethod() - his function will implement the most basic and standard version of Euler’s Method
 Return a list of the approximate (t, y) values.
 diffEquation - a variable that serves as a the differential equation that is needed to approximate. ex: t + y
 initialCon - a variable that contains the initial (t,y) value.
 h - a variable that acts as the step size
 n - a variable that serves as the step number
'''
def EulerMethod(diffEq, initialCon, h, n):
  t_0 = initialCon[0]
  y_0 = initialCon[1]

  # define the results list
  results_list = [(t_0, y_0)] # the t,y values will go in here

  # Initialize the t and y values
  t = t_0
  y = y_0 

  for counter in range(n+1):
    diffEq = DifferentialEquation(t,y) # update the new differentail equation 
    # Find the newest t and y values for the approximations
    y = y + h *  diffEq
    t = t + h 

    results_list.append(t, y) # add to thew results list.

'''DifferentialEquation() - A function that takes in t and y values and plugs them into the differential equation
  Returns the result of the differential equation
  t = the independent value
  y = the dependent value
'''
def DifferentialEquation(t, y):
  result = t + y
  return result



