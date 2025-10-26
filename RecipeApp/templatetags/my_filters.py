from django import template
import math

register = template.Library()

@register.filter
def ceil(value):
    try:
        return math.ceil(float(value))
    except:
        return value
@register.filter
def my_range(value):
    return range(1, int(value)+1)