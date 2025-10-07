from django.db import models
from smart_selects.db_fields import ChainedForeignKey
from django.utils import timezone


class Status(models.Model):
	'''
	Модель для статусов
	'''
	name = models.CharField(max_length=255, verbose_name='Название статуса', unique=True)
	description = models.CharField(max_length=500, verbose_name='Описание статуса', blank=True)

	def __str__(self):
		return f"{self.name}"

class Category(models.Model):
	name = models.CharField(max_length=255, verbose_name='Название категории', unique=True)
	description = models.CharField(max_length=500, verbose_name='Описание категории', blank=True)

	def __str__(self):
		return f"{self.name}"

class TypeAction(models.Model):
	'''
	Модель для описания типов действий
	'''
	name = models.CharField(max_length=255, verbose_name='Название типа', unique=True)
	description = models.CharField(max_length=500, verbose_name='Описание типа', blank=True)
	categories = models.ManyToManyField(Category, through='CategoryOfType')

	def __str__(self):
		return f"{self.name}"

class CategoryOfType(models.Model):
	'''
	Смежная модель под многие-к-многим
	'''
	type_action = models.ForeignKey(TypeAction, on_delete=models.CASCADE, related_name='category_links')
	category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='type_links')

	class Meta:
		constraints = [
			models.UniqueConstraint(fields=['type_action', 'category'], name='unique_type_category')
		]

	def __str__(self):
		return f"{self.type_action.name} -> {self.category.name}"

class SubCategory(models.Model):
	'''
	Модель под категории
	'''
	name = models.CharField(max_length=255, verbose_name='Название подкатегории', unique=True)
	description = models.CharField(max_length=500, verbose_name='Описание', blank=True)
	category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория', related_name='subcategories')

	def __str__(self):
		return f"{self.category.name} -> {self.name}"

class CashFlow(models.Model):
	'''
	Модель с движения финансовых средств
	'''
	creating_date = models.DateTimeField(default=timezone.now, verbose_name='Дата создания записи')
	status = models.ForeignKey(Status, on_delete=models.SET_NULL, null=True, verbose_name='Статус задачи')
	type_action = models.ForeignKey(TypeAction, on_delete=models.SET_NULL, null=True, verbose_name='Тип задачи')
	category = ChainedForeignKey(Category, 
		chained_field='type_action',
		chained_model_field='type_links__type_action',
		show_all=False, auto_choose=True, sort=True,
		on_delete=models.SET_NULL, null=True,
		verbose_name='Категория'
	)
	subcategory = ChainedForeignKey(SubCategory,
		chained_field='category',
		chained_model_field='category',
		show_all=False, auto_choose=True, sort=True,
		on_delete=models.SET_NULL, null=True,
		verbose_name='Подкатегория'
	)
	amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Сумма')
	description = models.CharField(max_length=500, verbose_name='Описание', blank=True)

	def __str__(self):
		return f"{self.creating_date} - {self.category.name} ({self.subcategory.name})"

