# SpaceX Launch Records Dashboard (Plotly Dash)
# Run: pip install pandas dash plotly  ->  python spacex_dash_app.py  ->  open http://127.0.0.1:8050
import pandas as pd
import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import plotly.express as px

spacex_df = pd.read_csv("spacex_launch_dash.csv")
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()

site_options = [{'label': 'All Sites', 'value': 'ALL'}] + \
               [{'label': s, 'value': s} for s in sorted(spacex_df['Launch Site'].unique())]

app = dash.Dash(__name__)
app.layout = html.Div(children=[
    html.H1('SpaceX Launch Records Dashboard',
            style={'textAlign': 'center', 'color': '#503D36', 'font-size': 40}),
    # TASK 1: launch site dropdown
    dcc.Dropdown(id='site-dropdown', options=site_options, value='ALL',
                 placeholder='Select a Launch Site here', searchable=True),
    html.Br(),
    # TASK 2: pie chart
    html.Div(dcc.Graph(id='success-pie-chart')),
    html.Br(),
    html.P("Payload range (Kg):"),
    # TASK 3: payload range slider
    dcc.RangeSlider(id='payload-slider', min=0, max=10000, step=1000,
                    marks={i: str(i) for i in range(0, 10001, 2500)},
                    value=[min_payload, max_payload]),
    # TASK 4: scatter chart
    html.Div(dcc.Graph(id='success-payload-scatter-chart')),
])


# TASK 2 callback: pie chart for all sites or one site
@app.callback(Output(component_id='success-pie-chart', component_property='figure'),
              Input(component_id='site-dropdown', component_property='value'))
def get_pie_chart(entered_site):
    if entered_site == 'ALL':
        return px.pie(spacex_df, values='class', names='Launch Site',
                      title='Total Successful Launches by Site')
    filtered_df = spacex_df[spacex_df['Launch Site'] == entered_site]
    counts = filtered_df['class'].value_counts().reset_index()
    counts.columns = ['class', 'count']
    return px.pie(counts, values='count', names='class',
                  title=f'Total Success vs. Failed Launches for site {entered_site}')


# TASK 4 callback: scatter chart filtered by site and payload range
@app.callback(Output(component_id='success-payload-scatter-chart', component_property='figure'),
              [Input(component_id='site-dropdown', component_property='value'),
               Input(component_id='payload-slider', component_property='value')])
def get_scatter_chart(entered_site, payload_range):
    low, high = payload_range
    df = spacex_df[(spacex_df['Payload Mass (kg)'] >= low) & (spacex_df['Payload Mass (kg)'] <= high)]
    title = 'Correlation between Payload and Success for all Sites'
    if entered_site != 'ALL':
        df = df[df['Launch Site'] == entered_site]
        title = f'Correlation between Payload and Success for {entered_site}'
    return px.scatter(df, x='Payload Mass (kg)', y='class', color='Booster Version Category', title=title)


if __name__ == '__main__':
    app.run(debug=False)
