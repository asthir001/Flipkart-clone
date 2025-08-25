from django import template

register = template.Library()

@register.filter
def get_key_value(content):
    return content['id']
