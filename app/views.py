from django.shortcuts import render
import plotly.express as px

# Create your views here.

def main_dashboard(request):
    context = {}
    df = px.data.gapminder().query("continent=='Oceania'")
    fig = px.line(df, x="year", y="lifeExp", color="country")
    plot_1 = fig.to_html()
    context["plot_1"]= plot_1
    return render(request, "content.html", context=context)