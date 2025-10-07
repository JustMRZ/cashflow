from django import forms
from core.models import CashFlow, Category, SubCategory

class CashFlowForm(forms.ModelForm):
	class Meta:
		model = CashFlow
		fields = [
			'creating_date', 
			'status',
			'type_action',
			'category',
			'subcategory',
			'amount',
			'description',
		]

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		instance = kwargs.get('instance', None)
		if instance:
			if instance.type_action:
				self.fields['category'].queryset = Category.objects.filter(
					type_links__type_action=instance.type_action
				).distinct()
			if instance.category:
				self.fields['subcategory'].queryset = SubCategory.objects.filter(
					category=instance.category
				)
