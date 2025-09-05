from pyecharts.options import LegendOpts
from pyecharts.charts import Line
from pyecharts import options as opts

line = Line()
line.add_xaxis(["China", "the USA", "the UK"])
line.add_yaxis("GDP", [30, 20, 10])

line.set_global_opts(
    title_opts=opts.TitleOpts(title="GDP展示", pos_left="center", pos_bottom="1%"),
    toolbox_opts=opts.ToolboxOpts(is_show=True),
    legend_opts=LegendOpts(is_show=True),
    visualmap_opts=opts.VisualMapOpts(is_show=True),
)

line.render()