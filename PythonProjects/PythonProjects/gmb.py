#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# In[1]:


get_ipython().run_line_magic('pip', 'install matplotlib')


# In[3]:


def gmb(n_years = 10, mu = 0.07, sigma = 0.15, steps_per_year = 12):

    dt = 1/ steps_per_year
    n_steps = n_years * steps_per_year
    xi = np.random.normal(size=n_steps)

    rets = ((1+mu)**dt) -1  + sigma*np.sqrt(dt)*xi
    return pd.DataFrame(rets)


# In[4]:


rets = gmb()


# In[5]:


rets.plot()


# In[6]:


wealth_index = (1 + rets).cumprod()
wealth_index.plot()


# In[7]:


def gmb(n_years = 10,n_scenarios = 50, mu = 0.07, sigma = 0.15, steps_per_year = 12, s_0 = 100):

    dt = 1/ steps_per_year
    n_steps = n_years * steps_per_year

    ret_p_1 = np.random.normal(loc=((1+mu)**dt), scale =sigma*np.sqrt(dt), size = (n_steps, n_scenarios)) 
   # rets =  pd.DataFrame(rets)
    return s_0 * pd.DataFrame(ret_p_1).cumprod() 


# In[8]:


#gmb().plot(legend = False, figsize=(14, 8))
gmb().plot(legend = False, figsize = (12, 6))


# In[9]:


def gmb_original(n_years = 10,n_scenarios = 100, mu = 0.07, sigma = 0.15, steps_per_year = 12, s_0 = 100):

    dt = 1/ steps_per_year
    n_steps = n_years * steps_per_year

    ret_p_1 = np.random.normal(loc=((1+mu)**dt), scale =sigma*np.sqrt(dt), size = (n_steps, n_scenarios)) 
   # rets =  pd.DataFrame(rets)
    return s_0 * pd.DataFrame(ret_p_1).cumprod()

def gmb_overwritten(n_years = 10,n_scenarios = 100, mu = 0.07, sigma = 0.0, steps_per_year = 12, s_0 = 100):

    dt = 1/ steps_per_year
    n_steps = n_years * steps_per_year

    ret_p_1 = np.random.normal(loc=((1+mu)**dt), scale =sigma*np.sqrt(dt), size = (n_steps, n_scenarios)) 
   # rets =  pd.DataFrame(rets)
    ret_p_1[0] = 1
    return s_0 * pd.DataFrame(ret_p_1).cumprod()

def gmb_prepend(n_years = 10,n_scenarios = 100, mu = 0.07, sigma = 0.0, steps_per_year = 12, s_0 = 100):

    dt = 1/ steps_per_year
    n_steps = n_years * steps_per_year

    ret_p_1 = np.random.normal(loc=((1+mu)**dt), scale =sigma*np.sqrt(dt), size = (n_steps, n_scenarios)) 
   # rets =  pd.DataFrame(rets)
    ret_p_1 = pd.concat([pd.DataFrame(np.ones((1, n_scenarios))), pd.DataFrame(ret_p_1)], ignore_index=True)
   # ret_p_1[0] = 1
    return s_0 * pd.DataFrame(ret_p_1).cumprod()


# In[10]:


gmb_original()


# In[11]:


gmb_original().iloc[-1:].mean(axis = 1)


# In[12]:


gmb_overwritten().iloc[-1:].mean(axis = 1)


# In[13]:


gmb_prepend().iloc[-1:].mean(axis = 1)


# In[6]:


def gmb(n_years = 10,n_scenarios = 100, mu = 0.07, sigma = 0.15, steps_per_year = 12, s_0 = 100):

    dt = 1/ steps_per_year
    n_steps = n_years * steps_per_year

    ret_p_1 = np.random.normal(loc=((1+mu)**dt), scale =sigma*np.sqrt(dt), size = (n_steps, n_scenarios)) 
   # rets =  pd.DataFrame(rets)
    ret_p_1 = pd.concat([pd.DataFrame(np.ones((1, n_scenarios))), pd.DataFrame(ret_p_1)], ignore_index=True)
   # ret_p_1[0] = 1
    return s_0 * pd.DataFrame(ret_p_1).cumprod()


# In[15]:


gmb().plot(legend = False, figsize = (12, 6))


# In[15]:


get_ipython().run_line_magic('pip', 'install ipywidgets')


# In[2]:


import ipywidgets as widgets

def func(n = 10):
    return n**n

widgets.interact(func)


# In[3]:


import ipywidgets as widgets

def func(n = 1000):
    return n**n

widgets.interact(func)


# In[7]:


def gmb_interactive(n_years = 10,n_scenarios = 100, mu = 0.07, sigma = 0.15, steps_per_year = 12, s_0 = 100):

    price = gmb(n_years = n_years,n_scenarios = n_scenarios, mu = mu, sigma = sigma, steps_per_year = steps_per_year, s_0 = s_0)
    terminal_wealth = price.iloc[-1]

    fig, (wealth_ax, hist_ax) = plt.subplots(nrows = 1, ncols = 2, sharey = True, gridspec_kw = {'width_ratios' : [2, 1]}, figsize = (12, 6))
    plt.subplots_adjust(wspace = 0)
    price.plot(ax = wealth_ax, legend=False)
    wealth_ax.axhline(y = s_0, ls = '--', color = 'black')
    terminal_wealth.plot.hist(ax =hist_ax, bins = 50, ec = 'white', color = 'skyblue',  orientation = 'horizontal' )

    # ax = price.plot(legend = False, figsize = (12, 6))
    # ax.axhline(y = s_0, ls = '--', color = 'black')




# In[8]:


widgets.interact(gmb_interactive, n_years = (1, 30), n_scenerios = (1, 1000), mu=(-0.1, 0.1, 0.01), sigma = (0, 0.3, 0.01), s_0 = (100, 1000))

