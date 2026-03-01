from django.urls import path, include

from MyApp import views

urlpatterns = [
    path('login/',views.login),
    path('login_post/',views.login_post),
    path('adminhome/',views.adminhome),
    path('changepassword/',views.changepassword),
    path('changepassword_post/',views.changepassword_post),
    path('Reviewapp/',views.Reviewapp),
    path('Reviewapp_post/',views.Reviewapp_post),
    path('Viewblockparent/',views.Viewblockparent),
    path('Viewblockparent_post/',views.Viewblockparrent_post),
    path('Viewregisteredparent/',views.Viewregisteredparent),
    path('Viewregisteredparent_post/',views.Viewregisteredparent_post),
    path('Viewunblockparent/',views.Viewunblockparent),
    path('Viewunblockparent/',views.Viewunblockparrent_post),
    path('blockparent/<id>',views.blockparent),
    path('unblockparent/<id>',views.unblockparent),

#     parernt

    path('parent_home/',views.parent_home),
    path('p_signup/', views.p_signup),
    path('p_signup_post/', views.p_signup_post),
    path('p_change_password/', views.p_change_password),
    path('p_change_password_post/', views.p_change_password_post),
    path('p_view_profile/', views.p_view_profile),
    path('p_edit_profile/', views.p_edit_profile),
    path('p_edit_profile_post/', views.p_edit_profile_post),
    path('p_child_phone_registration/', views.p_child_phone_registration),
    path('p_child_phone_registration_post/', views.p_child_phone_registration_post),
    path('p_view_call_logs/<id>', views.p_view_call_logs),
    path('p_view_call_logs_post/', views.p_view_call_logs_post),
    path('p_view_sms_logs/<id>', views.p_view_sms_logs),
    path('p_view_sms_logs_post/', views.p_view_sms_logs_post),
    path('p_view_contact_logs/<id>', views.p_view_contact_logs),
    path('p_view_contact_logs_post/', views.p_view_contact_logs_post),
    path('p_view_event/<id>', views.p_view_event),
    path('p_view_location_history/', views.p_view_location_history),
    path('p_send_review/', views.p_send_review),
    path('p_send_review_post/', views.p_send_review_post),
    path('p_control_phone/', views.p_control_phone),
    path('p_control_phone_post/', views.p_control_phone_post),
    path('p_view_phone/', views.p_view_phone),
    path('p_view_phone_post/', views.p_view_phone_post),

    path('and_insertcall/',views.and_insertcall),
    path('and_insertmessage/',views. and_insertmessage),
    path('and_insertlocation/',views.and_insertlocation),
    path('and_profile/',views.and_profile),
    path('and_insertcontact/',views.and_insertcontact),
    path('and_calenderevents/',views.and_calenderevents),


    path('edit_childphone/<id>',views.edit_childphone),
    path('child_phone_edit_post/',views.child_phone_edit_post),
    path('delete_child_phone/<id>',views.delete_child_phone),


    path('addzone/<id>', views.addzone),
    path('addzone_post/', views.addzone_post),
    path('viewzone/<id>', views.viewzone),
    path('zonesearch/', views.zonesearch),
    path('editzone_post/', views.editzone_post),
    path('editzone/<id>', views.editzone),
    path('deletezone/<id>', views.deletezone),
    path('default_zoneset/<id>', views.default_zoneset),
    # path`

]
