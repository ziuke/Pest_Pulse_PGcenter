from django.urls import path
from . import views

urlpatterns = [
    path ('',views.index),
    path ('about', views.about, name='about'),
    path ('contact', views.contact, name='contact'),
    path ('services', views.services, name='services'),
    path ('blog_details', views.blog_details, name='blog_details'),
    path ('blog', views.blog, name='blog'),
    path ('testimonials', views.testimonials, name='testimonials'),
    path('register/farmer/', views.register_farmer, name='register_farmer'),
    path('register/expert/', views.register_expert, name='register_expert'),
    path('register/shopkeeper/', views.register_shopkeeper, name='register_shopkeeper'),
    path('login/', views.user_login, name='login'),
    path('do_logout/', views.user_logout, name='do_logout'),
    path('experts/', views.expert_list, name='expert_list'),
    path('experts/approve/<int:user_id>/', views.approve_expert, name='approve_expert'),
    path('experts/reject/<int:user_id>/', views.reject_expert, name='reject_expert'),
   path('farmers/', views.farmer_list, name='farmer_list'),
   path('shopkeepers/', views.shopkeeper_list, name='shopkeeper_list'),
   path('community_chat/', views.community_chat, name='community_chat'),




path('pests/', views.pest_list, name='pest_list'),
    path('pests/add/', views.add_pest, name='add_pest'),
    path('pests/edit/<int:pest_id>/', views.edit_pest, name='edit_pest'),
    path('pests/delete/<int:pest_id>/', views.delete_pest, name='delete_pest'),
    path('pests_view/', views.pest_list_view, name='pest_list_view'),


     path('weeds/', views.weed_list, name='weed_list'),
    path('weeds/add/', views.add_weed, name='add_weed'),
    path('weeds/edit/<int:weed_id>/', views.edit_weed, name='edit_weed'),
    path('weeds/delete/<int:weed_id>/', views.delete_weed, name='delete_weed'),
    path('weeds_view/', views.weed_list_view, name='weed_list_view'),
    path('profile/', views.profile_detail, name='profile_detail'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),

    path('change_password/', views.change_password, name='change_password'),
     
     path('all_expert_list/', views.all_expert_list, name='all_expert_list'),
    path('chat/<int:expert_id>/', views.chat_with_expert, name='chat_with_expert'),
   path('expert_chats/', views.expert_chat_list, name='expert_chat_list'),
    path('expert/chat/<int:user_id>/', views.expert_private_chat, name='expert_private_chat'),



path('my-products/', views.my_products, name='my_products'),
    path('add-product/', views.add_product, name='add_product'),
    path('edit-product/<int:product_id>/', views.edit_product, name='edit_product'),
    path('delete-product/<int:product_id>/', views.delete_product, name='delete_product'),
    path('toggle-product/<int:product_id>/', views.toggle_product_availability, name='toggle_product_availability'),


    path('view_products/', views.view_shopkeeper_products, name='view_shopkeeper_products'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('buy/<int:product_id>/', views.buy_product, name='buy_product'),

 path('enquiries/', views.view_enquiries, name='view_enquiries'),
 

    # Send a new enquiry to a shopkeeper (or product)
    path('send-enquiry/<int:product_id>/', views.send_enquiry, name='send_enquiry'),


    path('enquiries/', views.shopkeeper_enquiries, name='shopkeeper_enquiries'),
    path('enquiries/reply/', views.reply_enquiry, name='reply_enquiry'),

    path('booking/<int:product_id>/', views.booking_page, name='booking_page'),
  path('buy/<int:product_id>/', views.buy_product, name='buy_product'),
    path('orders/', views.view_orders, name='view_orders'),
    path('sp_vieworders/', views.shopkeeper_orders, name='shopkeeper_orders'),

]