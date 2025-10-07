import django_filters
from django.forms import DateInput
from core.models import CashFlow

class CashFlowFilter(django_filters.FilterSet):
	# Фильтр по диапазону даты
	creating_date__gte = django_filters.DateFilter(
		field_name='creating_date',
		lookup_expr='gte',
		label='Дата с',
		widget=DateInput(attrs={'type': 'date'})
	)
	creating_date__lte = django_filters.DateFilter(
		field_name='creating_date',
		lookup_expr='lte',
		label='Дата по',
		widget=DateInput(attrs={'type': 'date'})
	)

	class Meta:
		model = CashFlow
		fields = {
			'status': ['exact'],
			'type_action': ['exact'],
			'category': ['exact'],
			'subcategory': ['exact'],
		}
