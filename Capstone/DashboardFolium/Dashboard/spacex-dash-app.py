# Import required libraries
import pandas as pd
import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output
import plotly.express as px

# Read the airline data into pandas dataframe
spacex_df = pd.read_csv("spacex_launch_dash.csv")
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()

# Create a dash application
app = dash.Dash(__name__)
dropdown_options = [
    {'label': 'All Sites', 'value': 'ALL'}
]
for site in spacex_df['Launch Site'].unique():
    dropdown_options.append({'label': site, 'value': site})
# Create an app layout
app.layout = html.Div(children=[
    # --- Título (ocupa todo el ancho) ---
    html.H1('SpaceX Launch Records Dashboard',
            style={'textAlign': 'center', 'color': '#503D36', 'font-size': 40}),
    
    html.Br(),

    # --- CONTENEDOR PRINCIPAL (FILA) ---
    # Usamos display: flex para poner los hijos uno al lado del otro
    html.Div(children=[
        
        # --- COLUMNA 1 (Izquierda) ---
        html.Div(children=[
            # TASK 1: Dropdown
            html.Label("Selecciona un sitio de lanzamiento:"), # Añadí una etiqueta para claridad
            dcc.Dropdown(id='site-dropdown',
                options=dropdown_options,
                value='ALL',
                placeholder="Select a Launch Site here",
                searchable=True
            ),
            html.Br(),

            # TASK 2: Pie Chart
            html.Div(dcc.Graph(id='success-pie-chart')),
        ], style={'flex': 1, 'padding': '20px'}), # flex: 1 hace que ocupe el 50% del espacio

        # --- COLUMNA 2 (Derecha) ---
        html.Div(children=[
            html.P("Payload range (Kg):"),
            
            # TASK 3: Slider
            dcc.RangeSlider(id='payload-slider',
                min=0, max=10000, step=1000,
                marks={0: '0',
                    2500: '2500',
                    5000: '5000',
                    7500: '7500',
                    10000: '10000'}, # Añadí el 10000 para que se vea el final
                value=[min_payload, max_payload]),
            
            html.Br(),

            # TASK 4: Scatter Chart
            html.Div(dcc.Graph(id='success-payload-scatter-chart')),
        ], style={'flex': 1, 'padding': '20px'}) # flex: 1 hace que ocupe el otro 50%

    ], style={'display': 'flex', 'flex-direction': 'row'}) # Cierra el contenedor flexible
])

# TASK 2:
# Add a callback function for `site-dropdown` as input, `success-pie-chart` as output
@app.callback(
    Output(component_id='success-pie-chart', component_property='figure'),
    Input(component_id='site-dropdown',component_property='value'))

def get_pie_chart(entered_site):
    filtered_df = spacex_df
    if entered_site == 'ALL':
        data = filtered_df
        fig = px.pie(data, values='class', 
        names='Launch Site', 
        title=entered_site)
        return fig
    else:
        data = filtered_df[filtered_df['Launch Site'] == entered_site]
        success_counts = data.groupby('class').size().reset_index(name='counts')
        fig = px.pie(success_counts, values='counts', 
        names='class', 
        title=entered_site)
        return fig
    

# TASK 4:
# Add a callback function for `site-dropdown` and `payload-slider` as inputs, `success-payload-scatter-chart` as output
@app.callback(
    Output(component_id='success-payload-scatter-chart', component_property='figure'),
    [Input(component_id='site-dropdown', component_property='value'), Input(component_id="payload-slider", component_property="value")])

def get_pie_chart(entered_site, payload_val):
    min_payload=payload_val[0]
    max_payload=payload_val[1]
    filtered_df = spacex_df
    filtered_df = filtered_df[filtered_df['Payload Mass (kg)'].between(min_payload, max_payload)]
    if entered_site == 'ALL':
        data = filtered_df
        fig = px.scatter(data, x="Payload Mass (kg)", y="class",color="Booster Version Category",
                         title="Payload VS Success")
        return fig
    else:
        data = filtered_df[filtered_df['Launch Site'] == entered_site]
        fig = px.scatter(data, x="Payload Mass (kg)", y="class",color="Booster Version Category",
                         title="Payload VS Success for "+entered_site)
        return fig
# Run the app
if __name__ == '__main__':
    app.run()
