from rest_framework import serializers
from core.models import Status, Category, TypeAction, CategoryOfType, SubCategory, Category
from rest_framework.validators import UniqueValidator

class BaseSerializer(serializers.ModelSerializer):
	'''
	Базовый сериализатор для объектов name + description
	'''
	name = serializers.CharField(
		max_length=255,
		validators=[UniqueValidator(queryset=None, message="Такое имя уже существует")]
	)

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		if 'name' in self.fields and hasattr(self.Meta, 'model'):
			self.fields['name'].validators[0].queryset = self.Meta.model.objects.all()

	def validate_name(self, value):
		if len(value) > 255:
			raise serializers.ValidationError("Название слишком длинное")
		return value

	def validate_description(self, value):
		if len(value) > 500:
			raise serializers.ValidationError("Описание слишком длинное")
		return value

class StatusSerializer(BaseSerializer):
	class Meta:
		model = Status
		fields = ['id', 'name', 'description']

class CategorySerializer(BaseSerializer):
	class Meta:
		model = Category
		fields = ['id', 'name', 'description']

class TypeActionSerializer(BaseSerializer):
	class Meta:
		model = TypeAction
		fields = ['id', 'name', 'description']


class SubCategorySerializer(BaseSerializer):
	category = serializers.PrimaryKeyRelatedField(
		queryset=Category.objects.all(),
		required=True
	)
	category_name = serializers.CharField(source='category.name', read_only=True)

	class Meta:
		model = SubCategory
		fields = ['id', 'name', 'description', 'category', 'category_name']

	def validate_category(self, value):
		if not Category.objects.filter(id=value.id).exists():
			raise serializers.ValidationError("Указанная категория не существует")
		return value

class CategoryOfTypeSerializer(serializers.ModelSerializer):
	'''
	Кастомный сереализтор под связь
	'''
	type_action = serializers.PrimaryKeyRelatedField(
		queryset=TypeAction.objects.all(),
		required=True
	)
	category = serializers.PrimaryKeyRelatedField(
		queryset=Category.objects.all(),
		required=True
	)
	type_action_name = serializers.CharField(source='type_action.name', read_only=True)
	category_name = serializers.CharField(source='category.name', read_only=True)

	class Meta:
		model = CategoryOfType
		fields = ['id', 'type_action', 'category', 'type_action_name', 'category_name']

	def validate(self, attrs):
		type_action = attrs.get('type_action')
		category = attrs.get('category')

		if CategoryOfType.objects.filter(type_action=type_action, category=category).exists():
			raise serializers.ValidationError("Такая связка type_action + category уже существует.")
		return attrs