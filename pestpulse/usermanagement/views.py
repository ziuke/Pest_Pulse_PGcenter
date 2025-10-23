from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def blog_details(request):
    return render(request, 'blog_details.html')
def blog(request):
    return render(request, 'blog.html')
def contact(request):
    return render(request, 'contact.html')
def services(request):
    return render(request, 'services.html')
def testimonials(request):
    return render(request, 'testimonials.html')


# accounts/views.py
from django.shortcuts import render, redirect
from .forms import FarmerRegistrationForm, ExpertRegistrationForm, ShopkeeperRegistrationForm
from django.contrib.auth import login, authenticate
from django.contrib import messages

# ----------------- Farmer Registration View -----------------
def register_farmer(request):
    if request.method == 'POST':
        form = FarmerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Farmer account created successfully!")
            return redirect('login')  # Replace with your login URL name
    else:
        form = FarmerRegistrationForm()
    return render(request, 'register_farmer.html', {'form': form})

# ----------------- Expert Registration View -----------------
def register_expert(request):
    if request.method == 'POST':
        form = ExpertRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Expert account created successfully!")
            return redirect('login')
    else:
        form = ExpertRegistrationForm()
    return render(request, 'register_expert.html', {'form': form})

# ----------------- Shopkeeper Registration View -----------------
def register_shopkeeper(request):
    if request.method == 'POST':
        form = ShopkeeperRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Shopkeeper account created successfully!")
            return redirect('login')
    else:
        form = ShopkeeperRegistrationForm()
    return render(request, 'register_shopkeeper.html', {'form': form})

# ----------------- Optional: Redirect admin creation -----------------
# Admin users are created via Django's `createsuperuser` command:
# py manage.py createsuperuser
# No view needed for admin registration.

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect
from django.contrib import messages

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)

            if user is not None:
                login(request, user)

                # 🧠 Determine user type
                if hasattr(user, 'farmerprofile'):
                    request.session['ut'] = 'farmer'
                    messages.success(request, f"Welcome Farmer {username}!")
                    return redirect('/')  # 👈 change to your farmer page URL name

                elif hasattr(user, 'expertprofile'):
                    request.session['ut'] = 'expert'
                    messages.success(request, f"Welcome Expert {username}!")
                    return redirect('/')  # 👈 change to your expert page URL name

                elif hasattr(user, 'shopkeeperprofile'):
                    request.session['ut'] = 'shopkeeper'
                    messages.success(request, f"Welcome Shopkeeper {username}!")
                    return redirect('/')  # 👈 change to your shopkeeper page URL name

                elif user.is_superuser:
                    request.session['ut'] = 'admin'
                    messages.success(request, f"Welcome Admin {username}!")
                    return redirect('/')  # Django admin page

                else:
                    messages.warning(request, "User type not recognized.")
                    return redirect('login')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid login details.")
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})

def user_logout(request):
    logout(request)
    request.session.flush()
    messages.info(request, "You have been logged out successfully.")
    return redirect('login')

# expertmanagement/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import *

def expert_list(request):
    experts = ExpertProfile.objects.filter(user__user_type='expert')
    return render(request, 'expert_list.html', {'experts': experts})

def approve_expert(request, user_id):
    expert = get_object_or_404(ExpertProfile, id=user_id)
    expert.status = 'approved'
    expert.save()
    return redirect('expert_list')

def reject_expert(request, user_id):
    expert = get_object_or_404(ExpertProfile, id=user_id)
    expert.status = 'rejected'
    expert.save()
    return redirect('expert_list')

def farmer_list(request):
    farmers = FarmerProfile.objects.all()  # Show all farmers
    return render(request, 'farmer_list.html', {'farmers': farmers})


def shopkeeper_list(request):
    shopkeepers = ShopkeeperProfile.objects.all()  # Show all shopkeepers
    return render(request, 'shopkeeper_list.html', {'shopkeepers': shopkeepers})
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from usermanagement.models import Message


from django.utils import timezone

@login_required
def community_chat(request):
    if request.method == "POST":
        content = request.POST.get('message')
        if content:
            Message.objects.create(sender=request.user, content=content, timestamp=timezone.now())
        return redirect('community_chat')

    messages = Message.objects.all().order_by('timestamp')
    return render(request, 'community_chat.html', {'messages': messages})



from django.shortcuts import render, redirect, get_object_or_404
from .models import Pest
from django.contrib.auth.decorators import login_required
from .forms import PestForm

@login_required
def pest_list(request):
    pests = Pest.objects.all()
    return render(request, 'pest_list.html', {'pests': pests})

@login_required
def add_pest(request):
    if request.method == 'POST':
        form = PestForm(request.POST)
        if form.is_valid():
            pest = form.save(commit=False)  # don't save yet
            pest.user = request.user
            form.save()
            return redirect('pest_list')
    else:
        form = PestForm()
    return render(request, 'pest_form.html', {'form': form})

@login_required
def edit_pest(request, pest_id):
    pest = get_object_or_404(Pest, id=pest_id)
    if request.method == 'POST':
        form = PestForm(request.POST, instance=pest)
        if form.is_valid():
            form.save()
            return redirect('pest_list')
    else:
        form = PestForm(instance=pest)
    return render(request, 'pest_form.html', {'form': form})

@login_required
def delete_pest(request, pest_id):
    pest = get_object_or_404(Pest, id=pest_id)
    pest.delete()
    return redirect('pest_list')


from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Pest

@login_required
def pest_list_view(request):
    pests = Pest.objects.all().order_by('id')  # fetch all pests
    return render(request, 'pest_list_view.html', {'pests': pests})




from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Weed
from .forms import WeedForm

@login_required
def weed_list(request):
    weeds = Weed.objects.all().order_by('id')
    return render(request, 'weed_list.html', {'weeds': weeds})

@login_required
def add_weed(request):
    if request.method == 'POST':
        form = WeedForm(request.POST)
        if form.is_valid():
            weed = form.save(commit=False)
            weed.user = request.user
            weed.save()
            return redirect('weed_list')
    else:
        form = WeedForm()
    return render(request, 'weed_form.html', {'form': form})

@login_required
def edit_weed(request, weed_id):
    weed = get_object_or_404(Weed, id=weed_id)
    if request.method == 'POST':
        form = WeedForm(request.POST, instance=weed)
        if form.is_valid():
            form.save()
            return redirect('weed_list')
    else:
        form = WeedForm(instance=weed)
    return render(request, 'weed_form.html', {'form': form})

@login_required
def delete_weed(request, weed_id):
    weed = get_object_or_404(Weed, id=weed_id)
    weed.delete()
    return redirect('weed_list')

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Weed

@login_required
def weed_list_view(request):
    weed = Weed.objects.all().order_by('id')  # fetch all pests
    return render(request, 'weed_list_view.html', {'weeds': weed})



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Register, ExpertProfile, FarmerProfile, ShopkeeperProfile
from .forms import ExpertProfileForm, FarmerProfileForm, ShopkeeperProfileForm

# -------------------------------
# View: Profile Detail
# -------------------------------
@login_required
def profile_detail(request):
    user = request.user
    try:
        user_data = Register.objects.get(id=user.id)
    except Register.DoesNotExist:
        return redirect('login')

    profile = None

    # Determine profile based on user type
    
    if user_data.user_type == 'expert':
        profile = ExpertProfile.objects.filter(user=user_data).first()
    elif user_data.user_type == 'farmer':
        profile = FarmerProfile.objects.filter(user=user_data).first()
    else:
        profile = ShopkeeperProfile.objects.filter(user=user_data).first()

    return render(request, 'profile_detail.html', {
        'user': user_data,
        'profile': profile
    })


# -------------------------------
# View: Edit Profile
# -------------------------------
@login_required
def edit_profile(request):
    user = request.user
    try:
        user_data = Register.objects.get(id=user.id)
    except Register.DoesNotExist:
        return redirect('login')

    profile = None
    form_class = None

    # Select correct profile and form class based on user type
    
    if user_data.user_type == 'expert':
        profile, _ = ExpertProfile.objects.get_or_create(user=user_data)
        form_class = ExpertProfileForm
    elif user_data.user_type == 'farmer':
        profile, _ = FarmerProfile.objects.get_or_create(user=user_data)
        form_class = FarmerProfileForm
    else:
        profile, _ = ShopkeeperProfile.objects.get_or_create(user=user_data)
        form_class = ShopkeeperProfileForm

    if request.method == 'POST':
        form = form_class(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile_detail')
    else:
        form = form_class(instance=profile)

    return render(request, 'edit_profile.html', {
        'form': form,
        'usertype': user_data.user_type
    })
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.shortcuts import render, redirect
from django.contrib import messages

@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()  # saves new password in DB
            update_session_auth_hash(request, user)  # prevents logout
            messages.success(request, 'Your password has been updated successfully.')
            return redirect('profile_detail')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PasswordChangeForm(user=request.user)

    return render(request, 'change_password.html', {'form': form})



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import ExpertProfile, Message
from django.contrib.auth import get_user_model

User = get_user_model()

@login_required
def all_expert_list(request):
    experts = ExpertProfile.objects.all()
    return render(request, 'all_expert_list.html', {'experts': experts})

@login_required
def chat_with_expert(request, expert_id):
    expert = get_object_or_404(User, id=expert_id)
    messages = Message.objects.filter(
        (models.Q(sender=request.user) & models.Q(receiver=expert)) |
        (models.Q(sender=expert) & models.Q(receiver=request.user))
    ).order_by('timestamp')

    if request.method == 'POST':
        content = request.POST.get('message')
        if content:
            Message.objects.create(sender=request.user, receiver=expert, content=content)
            return redirect('chat_with_expert', expert_id=expert.id)

    return render(request, 'private_chat.html', {'expert': expert, 'messages': messages})


from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from django.contrib.auth import get_user_model
from .models import Message

User = get_user_model()

@login_required
def expert_chat_list(request):
    # Only for experts
    if not hasattr(request.user, 'expertprofile'):
        return redirect('login')  # Or show error

    # Get distinct users who messaged the expert
    user_ids = Message.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user)
    ).exclude(
        Q(sender=request.user) & Q(receiver=request.user)
    ).values_list('sender', 'receiver')

    # Flatten IDs and remove duplicates, excluding self
    user_ids_flat = set([uid for tup in user_ids for uid in tup if uid != request.user.id])
    users = User.objects.filter(id__in=user_ids_flat)

    return render(request, 'expert_chat_list.html', {'users': users})

@login_required
def expert_private_chat(request, user_id):
    chat_user = get_object_or_404(User, id=user_id)
    
    messages = Message.objects.filter(
        (Q(sender=request.user) & Q(receiver=chat_user)) |
        (Q(sender=chat_user) & Q(receiver=request.user))
    ).order_by('timestamp')

    if request.method == 'POST':
        content = request.POST.get('message')
        if content:
            Message.objects.create(sender=request.user, receiver=chat_user, content=content)
            return redirect('expert_private_chat', user_id=chat_user.id)

    return render(request, 'expert_private_chat.html', {'chat_user': chat_user, 'messages': messages})

from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm  # We'll define this form below
from django.contrib import messages

# View to list all products
def my_products(request):
    products = Product.objects.all()
    return render(request, 'my_products.html', {'products': products})


# Add product
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            Product = form.save(commit=False)
            Product.shopkeeper = request.user
            form.save()
            messages.success(request, 'Product added successfully!')
            return redirect('my_products')
    else:
        form = ProductForm()
    return render(request, 'product_form.html', {'form': form, 'title': 'Add Product'})


# Edit product
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('my_products')
    else:
        form = ProductForm(instance=product)
    return render(request, 'product_form.html', {'form': form, 'title': 'Edit Product'})


# Delete product
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    messages.success(request, 'Product deleted successfully!')
    return redirect('my_products')


# Toggle product availability
def toggle_product_availability(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.available = not product.available
    product.save()
    messages.success(request, f"Product {'enabled' if product.available else 'disabled'} successfully!")
    return redirect('my_products')



# views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Enquiry
from .forms import EnquiryForm
from .models import ShopkeeperProfile

@login_required
# def view_shopkeeper_products(request):
#     # Get products uploaded by users with role 'shopkeeper' and that are available
#     shopkeepers = ShopkeeperProfile.objects.values_list('user', flat=True)
#     products = Product.objects.filter(shopkeeper__in=shopkeepers, available=True)
#     return render(request, 'view_products.html', {'products': products})

def view_shopkeeper_products(request):
    products = Product.objects.all().order_by('id')  # fetch all pests
    return render(request, 'view_products.html', {'products': products})


from django.contrib.auth.decorators import login_required

@login_required
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    form = EnquiryForm()

    if request.method == 'POST' and 'enquiry_submit' in request.POST:
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.farmer = request.user
            enquiry.product = product
            enquiry.save()
            messages.success(request, 'Enquiry sent to shopkeeper!')
            return redirect('product_detail', product_id=product.id)

    return render(request, 'product_details.html', {'product': product, 'form': form})
@login_required
def buy_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    if product.shopkeeper:
        messages.success(
            request,
            f"You have initiated a purchase for {product.name}. Please contact the shopkeeper: {product.shopkeeper.username}"
        )
    else:
        messages.error(request, f"Shopkeeper information is not available for {product.name}.")
    return redirect('booking_page')  # Replace with your actual booking view name
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product

@login_required
def booking_page(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)

    if request.method == 'POST':
        # Process booking form submission here, e.g. create an order
        messages.success(request, f'Booking confirmed for {product.name}!')
        return redirect('product_detail', product_id=product.id)

    return render(request, 'booking_page.html', {'product': product})

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Order
from django.core.exceptions import ValidationError

@login_required
def buy_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)

    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity < 1:
            messages.error(request, "Quantity must be at least 1.")
            return redirect('buy_product', product_id=product.id)
        if quantity > product.quantity:
            messages.error(request, f"Only {product.quantity} {product.quantity_type} available.")
            return redirect('buy_product', product_id=product.id)
        
        total_price = quantity * product.price

        # Create order
        order = Order.objects.create(
            product=product,
            buyer=request.user,
            shopkeeper=product.shopkeeper,
            quantity=quantity,
            total_price=total_price
        )
        
        messages.success(request, f"Order placed successfully for {quantity} {product.quantity_type} of {product.name}. Total price: ₹{total_price}")
        return redirect('view_orders')

    return render(request, 'buy_products.html', {'product': product})


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import Enquiry, Product
from .forms import EnquiryForm, EnquiryReplyForm

@login_required
def send_enquiry(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    shopkeeper = product.shopkeeper
    farmer = request.user

    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.product = product
            enquiry.farmer = farmer
            enquiry.sender = farmer
            enquiry.shopkeeper = shopkeeper
            enquiry.save()
            messages.success(request, 'Your enquiry has been sent to the shopkeeper!')
            return redirect('view_enquiries', product_id=product.id)
    else:
        form = EnquiryForm()

    return render(request, 'send_enquiry.html', {
        'form': form,
        'product': product,
        'shopkeeper': shopkeeper,
    })


@login_required
def view_enquiries(request):
    # Show all top-level enquiries where user is either farmer or shopkeeper involved
    enquiries = Enquiry.objects.filter(
        Q(farmer=request.user) | Q(shopkeeper=request.user),
        parent__isnull=True
    ).order_by('-sent_at')

    if request.method == 'POST':
        enquiry_id = request.POST.get('enquiry_id')
        parent_enquiry = get_object_or_404(Enquiry, id=enquiry_id)

        # Only allow reply if user is part of the enquiry
        if request.user != parent_enquiry.farmer and request.user != parent_enquiry.shopkeeper:
            messages.error(request, "You are not authorized to reply to this enquiry.")
            return redirect('view_enquiries')

        form = EnquiryReplyForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.farmer = parent_enquiry.farmer
            reply.shopkeeper = parent_enquiry.shopkeeper
            reply.sender = request.user
            reply.product = parent_enquiry.product
            reply.parent = parent_enquiry
            reply.save()
            messages.success(request, "Reply sent!")
            return redirect('view_enquiries')
    else:
        form = EnquiryReplyForm()

    return render(request, 'view_enquiries.html', {
        'enquiries': enquiries,
        'reply_form': form,
    })


from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from .models import Enquiry

@login_required
def shopkeeper_enquiries(request):
    # Only enquiries where current user is the shopkeeper (receiver)
    enquiries = Enquiry.objects.filter(shopkeeper=request.user, parent__isnull=True).order_by('-sent_at')

    return render(request, 'shopkeeper_enquiries.html', {'enquiries': enquiries})


from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.contrib import messages
from .models import Enquiry
from .forms import EnquiryReplyForm

@login_required
def reply_enquiry(request):
    if request.method == 'POST':
        enquiry_id = request.POST.get('enquiry_id')
        parent_enquiry = get_object_or_404(Enquiry, id=enquiry_id)

        # Check user is shopkeeper or sender involved
        if request.user != parent_enquiry.shopkeeper and request.user != parent_enquiry.sender:
            messages.error(request, "Not authorized to reply.")
            return redirect('shopkeeper_enquiries')

        form = EnquiryReplyForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.sender = request.user
            reply.shopkeeper = parent_enquiry.shopkeeper
            reply.product = parent_enquiry.product
            reply.parent = parent_enquiry
            reply.save()
            messages.success(request, "Reply sent!")
        else:
            messages.error(request, "Failed to send reply.")

    return redirect('shopkeeper_enquiries')



@login_required
def view_orders(request):
    orders = Order.objects.filter(buyer=request.user).order_by('-order_date')
    return render(request, 'view_orders.html', {'orders': orders})



from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Order

@login_required
def shopkeeper_orders(request):
    # Get orders where the product's shopkeeper is the current user
    orders = Order.objects.filter(product__shopkeeper=request.user).order_by('-order_date')
    print(orders,"ghjk")
    return render(request, 'shopkeeper_order_view.html', {'orders': orders})
