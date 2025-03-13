from ._anvil_designer import HomepageTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import anvil.media
import plotly.graph_objects as go
from datetime import datetime, date, timedelta
import time
import json

# Drop-down lists based on datatable entries
day_list = ['1','2','3','4','5','6','7','8','9','10','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26','27','28','29','30','31']
month_list = ['1','2','3','4','5','6','7','8','9','10','11','12'] 
year_list_start = ['2015','2016','2017','2018','2019','2020','2021','2022','2023','2024','2025']
year_list_end = ['2020','2021','2022','2023','2024']
asset_list = ['BTC','ETH']
bier_option_list = ['standard', 'long_only','long_trend', 'short_only', 'short_trend', 'trend_only','range_only']
er_option_list = ['standard', 'trend_only', 'range_only']
f_trend_option_list = ['standard', 'trend_only', 'range_only']
pa_option_list = ['standard', 'trend_only', 'range_only']
# user_list = [(user['user']) for user in app_tables.user_invests.search()]

class Homepage(HomepageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.start_day_drop_down.items = day_list    
    self.start_month_drop_down.items = month_list
    self.start_year_drop_down.items = year_list_start   

    self.end_day_drop_down.items = day_list    
    self.end_month_drop_down.items = month_list
    self.end_year_drop_down.items = year_list_end 
    
    self.asset_drop_down.items = asset_list 
    self.bier_option_drop_down.items = bier_option_list     
    self.er_option_drop_down.items = er_option_list
    self.f_trend_option_drop_down.items = f_trend_option_list          
    self.pa_option_drop_down.items = pa_option_list        

    self.image_report.visible = False
    self.image_frontier.visible = False
    self.image_frontier_assets.visible = False   
    self.ind_returns_plot.visible = False    

    self.bier_alt_btc.visible = False       
    self.bier_alt_eth.visible = False         
    self.bier_alt_sol.visible = False       
    self.bier_alt_bnb.visible = False         


    


  # -------------- Own support functions ----------------------------------  
  
  def convert_to_date(self, month, year):
    return datetime(int(year), int(month), 1)
  
  def convert_to_date_world(self, day, month, year):
    if int(day) < 10:
      day_str = '0' + day
    else:
      day_str = day
    if int(month) < 10:
      month_str = '0' + month
    else:
      month_str = month
    date_world = year + '-' + month_str + '-' + day_str
    print('Chosen date: ', date_world)
    return date_world
  
  def get_start_date(self):
    # Initial values for drop-down menu
    year_selected = '2019' 
    month_selected = '1' 
    day_selected = '1'     
    # Update values in case new field in drop-down is selected
    if self.start_day_drop_down.selected_value:
      day_selected = self.start_day_drop_down.selected_value
    if self.start_month_drop_down.selected_value:
      month_selected = self.start_month_drop_down.selected_value
    if self.start_year_drop_down.selected_value:
      year_selected = self.start_year_drop_down.selected_value
    return self.convert_to_date_world(day_selected, month_selected, year_selected)
  
  def get_end_date(self):
    # Initial values for drop-down menu
    year_selected = '2025' 
    month_selected = '1' 
    day_selected = '1'     
    # Update values in case new field in drop-down is selected
    if self.end_day_drop_down.selected_value:
      day_selected = self.end_day_drop_down.selected_value
    if self.end_month_drop_down.selected_value:
      month_selected = self.end_month_drop_down.selected_value
    if self.end_year_drop_down.selected_value:
      year_selected = self.end_year_drop_down.selected_value
    return self.convert_to_date_world(day_selected, month_selected, year_selected)
    
  def get_asset(self):
    # Initial values for drop-down menu
    asset_selected = 'btc'   
    # Update values in case new field in drop-down is selected
    if self.asset_drop_down.selected_value:
      asset_selected = self.asset_drop_down.selected_value
    return asset_selected.lower()   

  def get_bier_option(self):
    # Initial values for drop-down menu
    option_selected = 'trend_only'   
    # Update values in case new field in drop-down is selected
    if self.bier_option_drop_down.selected_value:
      option_selected = self.bier_option_drop_down.selected_value
    return option_selected.lower() 

  def get_er_option(self):
    # Initial values for drop-down menu
    option_selected = 'trend_only'   
    # Update values in case new field in drop-down is selected
    if self.er_option_drop_down.selected_value:
      option_selected = self.er_option_drop_down.selected_value
    return option_selected.lower() 

  def get_f_trend_option(self):
    # Initial values for drop-down menu
    option_selected = 'standard'   
    # Update values in case new field in drop-down is selected
    if self.f_trend_option_drop_down.selected_value:
      option_selected = self.f_trend_option_drop_down.selected_value
    return option_selected.lower() 

  def get_price_action_option(self):
    # Initial values for drop-down menu
    option_selected = 'trend_only'   
    # Update values in case new field in drop-down is selected
    if self.pa_option_drop_down.selected_value:
      option_selected = self.pa_option_drop_down.selected_value
    return option_selected.lower() 

    
  def get_bier_alt_assets(self):
    asset_list = []
    # Update list with checked assets
    if self.bier_alt_btc.checked:
      asset_list.append('BTC')
    if self.bier_alt_eth.checked:
      asset_list.append('ETH')  
    if self.bier_alt_sol.checked:
      asset_list.append('SOL')
    if self.bier_alt_bnb.checked:
      asset_list.append('BNB')    
    return asset_list 
  
  def get_f_trend_assets(self):
    asset_list = []
    # Update list with checked assets
    if self.f_trend_btc.checked:
      asset_list.append('BTC')
    if self.f_trend_eth.checked:
      asset_list.append('ETH')  
    if self.f_trend_sol.checked:
      asset_list.append('SOL')
    if self.f_trend_bnb.checked:
      asset_list.append('BNB')
    if self.f_trend_gold.checked:
      asset_list.append('GOLD')       
    return asset_list     

  def get_price_action_assets(self):
    asset_list = []
    # Update list with checked assets
    if self.pa_btc.checked:
      asset_list.append('BTC')
    if self.pa_eth.checked:
      asset_list.append('ETH')  
    if self.pa_sol.checked:
      asset_list.append('SOL')
    if self.pa_bnb.checked:
      asset_list.append('BNB')    
    return asset_list   

  def read_strategies(self):
    # Read Check Boxes and returns 1 for every checked box, otherwise 0
    dict_strat = {}
  
    dict_strat['bier'] = self.bier_check_box.checked
    dict_strat['deribit'] = self.deribit_check_box.checked  
    dict_strat['imatrix'] = self.imatrix_check_box.checked
    dict_strat['calendar'] = self.calendar_check_box.checked    
    dict_strat['er'] = self.er_check_box.checked  
    dict_strat['gg'] = self.golden_gate_check_box.checked   
    dict_strat['bier_alt'] = self.bier_alt_check_box.checked
    dict_strat['f_trend'] = self.f_trend_check_box.checked          
    dict_strat['price_action'] = self.pa_check_box.checked   
    
    return dict_strat


  def read_options(self):
    # Read Check Boxes and returns 1 for every checked box, otherwise 0
    dict_options = {}
           
    dict_options['bier_option'] = self.get_bier_option()      
    dict_options['er_option'] = self.get_er_option() 
    dict_options['bier_alt_option'] = 'standard'      
    dict_options['f_trend_option'] = self.get_f_trend_option()       
    dict_options['pa_option'] = self.get_price_action_option()    

    return dict_options
  
  def read_leverage(self, bier_lev, bier_alt_lev, er_lev, gg_lev, f_trend_lev, calendar_lev, pa_lev, imatrix_lev):
    lev_dict = {
        'bier_lev': float(bier_lev),
        'bier_alt_lev': float(bier_alt_lev),
        'er_lev': float(er_lev),
        'gg_lev': float(gg_lev),
        'f_trend_lev': float(f_trend_lev),
        'calendar_lev': float(calendar_lev),
        'price_action_lev': float(pa_lev),      
        'imatrix_lev': float(imatrix_lev)
    }
    return lev_dict
  
  # -------------- Own functions ----------------------------------  
   
  def update_graphs_button_click(self, **event_args):
    """This method is called when the button is clicked"""     
    start_date_selected = self.get_start_date()   
    end_date_selected = self.get_end_date()       
    #end_date_selected = '2024-01-01'
    #asset_selected = self.get_asset()   
    show_report = self.show_report_check_box.checked
    show_frontier = self.show_frontier_check_box.checked
    show_ind_returns = self.show_ind_returns_check_box.checked

    strategies_selected = self.read_strategies() 
    options_selected = self.read_options()   
    print('Strategies: ', strategies_selected)
    print('Options: ', options_selected)    

    # Read the indivudual strategy leverage values and store in a dict
    strategy_lev = self.read_leverage(self.bier_lev.text, self.bier_alt_lev.text, self.er_lev.text, self.gg_lev.text, self.f_trend_lev.text, self.calendar_lev.text, self.pa_lev.text, self.imatrix_lev.text)
    print('Leverage: ', strategy_lev)
    
    if show_report:
      self.image_report.visible = True     
      self.image_report.source = anvil.server.call('plot_report', start_date_selected, end_date_selected, strategies_selected, options_selected, strategy_lev) 
    
    if show_frontier:
      self.image_frontier.visible = True
      self.image_frontier_assets.visible = True         
      #self.image_frontier.source = anvil.server.call('plot_frontier', start_date_selected, bier_option_selected, er_option_selected)        
      self.image_frontier_assets.source = anvil.server.call('plot_frontier_assets', start_date_selected, end_date_selected, bier_selected, deribit_selected, imatrix_selected, calendar_selected, er_selected, gg_selected, bier_alt_selected, f_trend_selected,
                                                            bier_option_selected, er_option_selected, bier_alt_option_selected, f_trend_option_selected, strategy_lev)  
    
    if show_ind_returns:
      self.ind_returns_plot.visible = True
      fig_json = anvil.server.call('plot_ind_return_chart', start_date_selected, end_date_selected, strategies_selected, options_selected, strategy_lev)
      self.ind_returns_plot.figure = json.loads(fig_json) 


  def autoload_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    strategies_selected = self.read_strategies()
    bier_alt_assets_selected = self.get_bier_alt_assets()
    f_trend_assets_selected = self.get_f_trend_assets()
    price_action_assets_selected = self.get_price_action_assets()   
    
    anvil.server.call('create_all_strategy_returns', strategies_selected, bier_alt_assets_selected, f_trend_assets_selected, price_action_assets_selected)       
    #anvil.server.call('create_all_strategy_returns', er_selected, gg_selected, imatrix_selected, calendar_selected, deribit_selected, bier_selected, bier_alt_selected, bier_alt_assets_selected, f_trend_selected, f_trend_assets_selected)       

  
  def bier_alt_check_box_change(self, **event_args):
    """This method is called when this checkbox is checked or unchecked"""
    bier_alt_selected = self.bier_alt_check_box.checked
    if bier_alt_selected:
      self.bier_alt_btc.visible = True
      self.bier_alt_eth.visible = True         
      self.bier_alt_sol.visible = True       
      self.bier_alt_bnb.visible = True          
    else:
      self.bier_alt_btc.visible = False    
      self.bier_alt_eth.visible = False         
      self.bier_alt_sol.visible = False       
      self.bier_alt_bnb.visible = False         

  def f_trend_check_box_change(self, **event_args):
    """This method is called when this checkbox is checked or unchecked"""
    f_trend_selected = self.f_trend_check_box.checked
    if f_trend_selected:
      self.f_trend_btc.visible = True
      self.f_trend_eth.visible = True         
      self.f_trend_sol.visible = True       
      self.f_trend_bnb.visible = True          
      self.f_trend_gold.visible = True        
    else:
      self.f_trend_btc.visible = False
      self.f_trend_eth.visible = False         
      self.f_trend_sol.visible = False       
      self.f_trend_bnb.visible = False          
      self.f_trend_gold.visible = False     

  def pa_check_box_change(self, **event_args):
    """This method is called when this checkbox is checked or unchecked"""
    price_action_selected = self.pa_check_box.checked
    if price_action_selected:
      self.pa_btc.visible = True
      self.pa_eth.visible = True         
      self.pa_sol.visible = True       
      self.pa_bnb.visible = True          
    else:
      self.pa_btc.visible = False    
      self.pa_eth.visible = False         
      self.pa_sol.visible = False       
      self.pa_bnb.visible = False  

     
    





 





  










