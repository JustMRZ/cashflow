from django.shortcuts import render, redirect, get_object_or_404
from core.models import Status, Category, TypeAction, CategoryOfType, SubCategory, CashFlow
from core.forms import CashFlowForm
from rest_framework import viewsets, status
from rest_framework.response import Response
from core.serializers import *
from rest_framework.permissions import AllowAny
from django.views.generic import UpdateView, DeleteView
from django.urls import reverse_lazy
from core.filters import CashFlowFilter
from django.views import View

class BaseModelViewSet(viewsets.ModelViewSet):
	'''
	Базовый ViewSet для GRUD операций для моделей под удобный вывод
	'''

	def list(self, request, *args, **kwargs):
		queryset = self.filter_queryset(self.get_queryset())
		serializer = self.get_serializer(queryset, many=True)
		return Response({'res': True, 'data': serializer.data})

	def create(self, request, *args, **kwargs):
		serializer = self.get_serializer(data=request.data)
		serializer.is_valid(raise_exception=True)
		self.perform_create(serializer)
		return Response({'res': True, 'data': 'Объект создан'}, status=status.HTTP_201_CREATED)

	def partial_update(self, request, *args, **kwargs):
		instance = self.get_object()
		serializer = self.get_serializer(instance, data=request.data, partial=True)
		serializer.is_valid(raise_exception=True)
		self.perform_update(serializer)
		return Response({'res': True, 'data': 'Данные обновлены'})

	def update(self, request, *args, **kwargs):
		instance = self.get_object()
		serializer = self.get_serializer(instance, data=request.data, partial=False)
		serializer.is_valid(raise_exception=True)
		self.perform_update(serializer)
		return Response({'res': True, 'data': 'Данные обновлены'})

	def destroy(self, request, *args, **kwargs):
		instance = self.get_object()
		self.perform_destroy(instance)
		return Response({'res': True, 'data': 'Объект удалён'})

class StatusViewSet(BaseModelViewSet):
	'''
	Работа со статусом
	GET /status/ - Получение всех статусов
	GET /status/?id=1 - Получение статуса по id
	POST /status/ - Создание нового статуса
	PATCH /status/{pk}/ - Частичное обновление
	PUT /status/{pk}/ - Полное обновление
	DELETE /status/{pk}/ - Удаление
	'''
	queryset = Status.objects.all()
	serializer_class = StatusSerializer
	filterset_fields = ['id']
	permission_classes = [AllowAny]


class CategoryViewSet(BaseModelViewSet):
	'''
	Работа со статусом
	GET /category/ - Получение всех
	GET /category/?id=1 - Получение по id
	POST /category/ - Создание нового
	PATCH /category/{pk}/ - Частичное обновление
	PUT /category/{pk}/ - Полное обновление
	DELETE /category/{pk}/ - Удаление
	'''
	queryset = Category.objects.all()
	serializer_class = CategorySerializer
	filterset_fields = ['id']
	permission_classes = [AllowAny]


class TypeViewSet(BaseModelViewSet):
	'''
	Работа со статусом
	GET /type_action/ - Получение всех
	GET /type_action/?id=1 - Получение по id
	POST /type_action/ - Создание нового
	PATCH /type_action/{pk}/ - Частичное обновление
	PUT /type_action/{pk}/ - Полное обновление
	DELETE /type_action/{pk}/ - Удаление
	'''
	queryset = TypeAction.objects.all()
	serializer_class = TypeActionSerializer
	filterset_fields = ['id']
	permission_classes = [AllowAny]

class SubCategoryViewSet(BaseModelViewSet):
	'''
	Работа со статусом
	GET /subcat/ - Получение всех
	GET /subcat/?id=1 - Получение по id
	POST /subcat/ - Создание нового
	PATCH /subcat/{pk}/ - Частичное обновление
	PUT /subcat/{pk}/ - Полное обновление
	DELETE /subcat/{pk}/ - Удаление
	'''
	queryset = SubCategory.objects.all()
	serializer_class = SubCategorySerializer
	filterset_fields = ['id', 'name', 'category']
	permission_classes = [AllowAny]

class CategoryOfTypeViewSet(BaseModelViewSet):
	'''
	Работа со статусом
	GET /cat_of_type/ - Получение всех
	GET /cat_of_type/?... - Получение по атрибутам
	POST /cat_of_type/ - Создание нового
	PATCH /cat_of_type/{pk}/ - Частичное обновление
	PUT /cat_of_type/{pk}/ - Полное обновление
	DELETE /cat_of_type/{pk}/ - Удаление
	'''
	queryset = CategoryOfType.objects.all()
	serializer_class = CategoryOfTypeSerializer
	filterset_fields = ['type_action', 'category']
	permission_classes = [AllowAny]

def setup(request):
	'''
	Страница настроек
	'''
	return render(request, 'setup.html')


def cashflowСreate(request):
	'''
	Функция создания ответа
	'''
	if request.method == 'POST':
		form = CashFlowForm(request.POST)
		if form.is_valid():
			form.save()
			return redirect('home')
	else:
		form = CashFlowForm()
	return render(request, 'create.html', {'form': form})

class CashFlowUpdateView(UpdateView):
	'''
	CBV для обновления данных
	'''
	model = CashFlow
	form_class = CashFlowForm
	template_name = 'create.html'
	success_url = reverse_lazy('home')


def cashflow_list(request):
	'''
	Функция отображения
	'''
	cashflows = CashFlow.objects.all().select_related(
		'status', 'type_action', 'category', 'subcategory'
	)
	cashflow_filter = CashFlowFilter(request.GET, queryset=cashflows)
	cashflows = cashflow_filter.qs

	sort = request.GET.get('sort', 'desc')
	if sort == 'asc':
		cashflows = cashflows.order_by('creating_date')
	else:
		cashflows = cashflows.order_by('-creating_date')
	params = request.GET.copy()
	if 'sort' in params:
		params.pop('sort')

	return render(request, 'index.html', {
		'filter': cashflow_filter,
		'cashflows': cashflows,
		'sort': sort,
		'params': params.urlencode(),
	})

class CashFlowDeleteView(View):
	'''
	Удаление записий
	'''
	def post(self, request, pk):
		cashflow = get_object_or_404(CashFlow, pk=pk)
		cashflow.delete()
		return redirect(reverse_lazy('home'))