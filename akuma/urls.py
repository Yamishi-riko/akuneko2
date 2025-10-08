from django.urls import path


from .import views

urlpatterns = [
    path('',views.index_view, name='index'),
    path('akuma/', views.ListAkumaView.as_view(), name="list-akuma"),
    path('akuma/<int:pk>/detail/', views.DetailAkumaView.as_view(), name="detail-akuma"),
    path('akuma/create/', views.CreateAkumaView.as_view(), name="create-akuma"),
    path('akuma/<int:pk>/delete/', views.DeleteAkumaView.as_view(), name="delete-akuma"),
    path('akuma/<int:pk>/update/', views.UpdateAkumaView.as_view(), name='update-akuma'),
    path('akuma/<int:akuma_id>/review/', views.CreateReviewView.as_view(), name='review'),
    ]