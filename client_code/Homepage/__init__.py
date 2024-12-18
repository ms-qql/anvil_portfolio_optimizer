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
year_list_start = ['2019','2020','2021','2022','2023','2024']
asset_list = ['BTC','ETH']
# user_list = [(user['user']) for user in app_tables.user_invests.search()]

class Homepage(HomepageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)
    self.start_day_drop_down.items = day_list    
    self.start_month_drop_down.items = month_list
    self.start_year_drop_down.items = year_list_start   
    self.asset_drop_down.items = asset_list      
    #anvil.server.call('create_tables') # Only needed, if there are new tables   
    self.image_pie_chart.source = anvil.server.call('plot_weights')    
    #self.image_frontier.source = anvil.server.call('plot_frontier')        
    #self.image_frontier_assets.source = anvil.server.call('plot_frontier_assets')  
    self.image_report.source = anvil.server.call('plot_report')       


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
    year_selected = '2024' 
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

  def get_asset(self):
    # Initial values for drop-down menu
    asset_selected = 'btc'   
    # Update values in case new field in drop-down is selected
    if self.asset_drop_down.selected_value:
      asset_selected = self.asset_drop_down.selected_value
    return asset_selected.lower()   
    
  # -------------- Own functions ----------------------------------  
   
  def update_graphs_button_click(self, **event_args):
    """This method is called when the button is clicked"""     
    start_date_selected = self.get_start_date()   
    asset_selected = self.get_asset()   
    strategy_selected = 'Matrix' #self.get_strategy()         
    autodate_checked = self.autodate_check_box.checked  
    filt_extremes_checked = self.filter_double_extremes_check_box.checked
    tf_selected = '4h' #self.get_timeframe()   

    min_peak = int(self.min_peak_text_box.text)
    vert_dist = int(self.vert_dist_text_box.text)    
    peak_dist = int(self.peak_dist_text_box.text)      
    peak_width = int(self.peak_width_text_box.text)      
    peak_prominence = int(self.peak_prominence_text_box.text)  
    smooth_factor = int(self.smooth_factor_text_box.text)
    rewind = int(self.rewind_text_box.text)  
      
    calc_json = anvil.server.call('calc_all', autodate_checked, start_date_selected, asset_selected, strategy_selected, tf_selected, min_peak, vert_dist, peak_dist, peak_width, peak_prominence, rewind, filt_extremes_checked, smooth_factor)
    
    fig_json = anvil.server.call('update_price_chart', calc_json)
    self.price_plot.figure = json.loads(fig_json) #get data from DB
    fig_json = anvil.server.call('update_strategy_chart', calc_json)    
    self.strategy_plot.figure = json.loads(fig_json)
    #fig_json = anvil.server.call('update_strategy_chart_4h')
    #self.strategy_4h_plot.figure = json.loads(fig_json)   
      
  
  # Check & execute Trade
  def check_trade_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    anvil.server.call('auto_execute_trade', False, True)    # Long, Short    

  def long_trade_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    anvil.server.call('auto_execute_trade', True, False)    # Long, Short
    
    # Execute Trade - OLD
  def button_1_click(self, **event_args):
    """This method is called when the button is clicked"""
    # Read input
    '''if self.input_multiplier.text:
      multiplier_selected = float(self.input_multiplier.text)
    else:
      multiplier_selected = 1.0'''
    multiplier_selected = self.get_multiplier()
    asset_selected = self.get_asset() 
    exchange_selected = self.get_exchange()     
    user_selected = self.get_user() 
    direction_selected = self.get_direction()  
    close_trade_checked = self.close_trade_check_box.checked
    open_trade_checked = self.open_trade_check_box.checked  
    #f"Write table: Free Collateral of {free_collateral:.2f} USD and position of {position_size:.4f} {asset_perp}"
    alert_message = f"{user_selected} to trade {asset_selected} {direction_selected} on Exchange {exchange_selected} with Order Close = {close_trade_checked} and Open = {open_trade_checked}  and Multiplier {multiplier_selected} "
    ok_clicked = alert(content=alert_message, title='Are you sure?', large=True)
    if ok_clicked:
      print('Execution Button pressed!')         
      # Close existing trade
      if close_trade_checked:
        anvil.server.call('create_close_trade_signal',exchange_selected,asset_selected, user_selected, direction_selected)
        anvil.server.call('auto_execute_orders',exchange_selected, user_selected) 
        anvil.server.call('delete_tradeexecution_table')        
        # Add delay
        #time.sleep(10) # wait for x seconds to finish the close market order
      # Open new trade
      if open_trade_checked:
        anvil.server.call('create_open_trade_signal',exchange_selected,asset_selected, user_selected, direction_selected, multiplier_selected) 
        anvil.server.call('auto_execute_orders',exchange_selected, user_selected)  
        anvil.server.call('delete_tradeexecution_table')

  def autoload_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    anvil.server.call('auto_import_matrix_bot_btc')

  def test_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    anvil.server.call('auto_check_trade') #auto_check_stats')
    #anvil.server.call('add_row_matrix_trades', 'matrix_trades', '2023-10-23 10:00', 'btc', 'matrix-combi', 30000, 'Short')

  def backtest_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    self.backtest_equity_plot.visible = True   
    df_json = anvil.server.call('save_backtest_score')
    fig_json = anvil.server.call('perform_backtest', df_json)
    self.backtest_equity_plot.figure = json.loads(fig_json)













  










