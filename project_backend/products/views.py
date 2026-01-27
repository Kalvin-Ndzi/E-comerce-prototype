from django.shortcuts import render
from rest_framework.views import APIView
# Create your views here.

# CRUD for categories
class CategoryView(APIView):
    '''
    endpoints for handling categories
    '''
    def post():
        '''
        create a category
        '''
        pass 

    def get():
        '''
        get all categories
        '''
        pass 

    def patch():
        '''
        update category details
        '''
        pass 

    def delete():
        '''
        delete a category
        '''
        pass 

class ProductView(APIView):
    '''
    endpoints for handling products
    '''
    def post():
        '''
        create a product
        '''
        pass
    def get():
        '''
        get all products list
        '''
        pass

class ProductDetailView(APIView):
    '''
    endpoints for dealing with product details
    '''
    def get(product_id):
        '''
        get the product details using it's id(should be parameter) this should show all Variants
        '''
        pass 

    def patch(product_id):
        '''
        update the product details
        '''
        pass 

    def delete(product_id): 
        '''
        delete the product
        '''
        pass

class ProductVariantView(APIView):
    '''
    endpoint for handling product Variants.
    no get method because it is assumed to be aailable through the productDetails get endpoint
    '''
    def patch(product_id):
        '''
        update the product Variant
        '''
        pass 

    def delete(product_id): 
        '''
        delete the product Variant
        '''
        pass 

    def post():
        '''
        add a product Variant
        '''
        pass

class ProductReiewView(APIView):
    '''
    endpoint for manageing product reiews
    '''
    def post():
        '''
        add a reiew
        '''
        pass

    def get():
        '''
        get all project reiews for a product
        '''

class ProductReiewDetailiew(APIView):
    '''
    endpoint for managing reiew details
    '''
    def patch():
        '''
        update a product reiew
        '''
        pass 

    def delete():
        '''
        delete a product reiew
        '''
        pass 


# NEXT STEPS: 
# 1. work on refining models and making migrations
# 2. work on utils.py and make sure they're working
# 3. look at the api endpoint blueprint and design optimized serializers 
# 4. implement iews for each models as aboe
# 5. addd the urls 
# 6. write test cases for all functionalities