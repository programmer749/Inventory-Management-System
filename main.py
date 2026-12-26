import json
import os
BASE_DIR=os.path.dirname(os.path.abspath(__file__))
FILE_PATH=os.path.join(BASE_DIR,"products.json")
try:
	with open(FILE_PATH,"r") as file:
		products=json.load(file)
except FileNotFoundError:
	products=[]
except json.JSONDecodeError:
	print("Error: products.json contains corrupted json data!")
	raise SystemExit
def save_products(products):
	with open(FILE_PATH,"w") as file:
		json.dump(products, file, indent=4)
def add_product(products):
	while True:
		try:
			no_of_products=int(input("Enter number of products you want to add:"))
			if no_of_products<=0:
				print("Please enter number greater than zero!")
			else:
				break
		except ValueError:
			print("Invalid Value!")
	i=0
	while i<no_of_products:
		product={}
		while True:
			product_name=input("Enter product name:").lower().strip()
			if product_name=="":
				print("Product name cannot be empty!")
			else:
				duplicate=False
				for existing_product_name in products:
					if product_name==existing_product_name["product_name"].lower():
						duplicate=True
						break
				if duplicate:
					print("This name is already registered!")
				else:
					break
		while True:
			try:
				price=int(input("Enter product price:"))
				if price<0:
					print("Price cannot be negative!")
				else:
					break
			except ValueError:
				print("Invalid Value!")
		while True:
			try:
				stock=int(input("Enter product stock:"))
				if stock<0:
					print("Stock cannot be negative!")
				else:
					break
			except ValueError:
				print("Invalid Value!")
		product["product_name"]=product_name
		product["price"]=price
		product["stock"]=stock
		products.append(product)
		print("===================")
		i+=1
def display_products(products):
	if len(products)==0:
		print("Product not found!")
		return
	else:
		count=1
		for product in products:
			print("Product no:",count)
			for key,value in product.items():
				print(key,":",value)
			print("=================")
			count+=1
def search_product_by_name(products):
			search_product_name=input("Enter product name you want to search for:").strip().lower()
			if search_product_name=="":
				print("search product name cannot be empty!")
			else:
				found=False
				for product in products:
					if search_product_name==product["product_name"]:
						found=True
						for key,value in product.items():
							print(key,":",value)
				if found==False:
					print("Product not found!")
def update_product_price(products):
	update_product_name=input("Enter product name you want to update:").lower().strip()
	if update_product_name=="":
		print("Update product name cannot be empty!")
	else:
		found=False
		for product in products:
			if update_product_name==product["product_name"]:
				found=True
				while True:
					try:
						updated_price=int(input("Enter updated price:"))
						if updated_price<0:
							print("Updated price cannot be negative!")
						else:
							product["price"]=updated_price
							break
					except ValueError:
						print("Invalid Value!")
		if found==False:
			print("This product name not found!")
def update_product_stock(products):
	update_product_name=input("Enter product name you want to update:").lower().strip()
	if update_product_name=="":
		print("Product name cannot be empty!")
	else:
		found=False
		for product in products:
			if update_product_name==product["product_name"]:
				found=True
				while True:
					try:
						updated_stock=int(input("Enter updated stock:"))
						if updated_stock<0:
							print("Updated stock cannot be negative!")
						else:
							product["stock"]=updated_stock
							break
					except ValueError:
						print("Inavlid Value!")
		if found==False:
			print("This product name is not found!")
def delete_product(products):
	if len(products)==0:
		print("Product not found!")
		return
	else:
		delete_product_name=input("Enter product name you want to delete:").lower().strip()
		if delete_product_name=="":
			print("Product name cannot be empty!")
		else:
			found=False
			for product in products:
				if delete_product_name==product["product_name"]:
					found=True
					products.remove(product)
					print("Product deleted successfully!")
					return
			if found==False:
				print("This product name not found!")
def total_inventory_value(products):
	if len(products)==0:
		print("Product not found!")
		return
	else:
		total_value=0
		for product in products:
			subtotal=product["price"]*product["stock"]
			total_value += subtotal
		print("Total inventory value:",total_value)
def low_stock_products(products):
	if len(products)==0:
		print("Product not found!")
		return
	else:
		found=False
		for product in products:
			if product["stock"]<5:
				found=True
				for key,value in product.items():
					print(key,":",value)
				print("===================")
		if found==False:
			print("No product with low stock found!")
def inventory_report(products):
	if len(products)==0:
		print("Product not found!")
		return
	total_products=len(products)
	print("Total products:",total_products)
	total_inventory_value(products)
	low_stock_products(products)
	expensive_product=products[0]["product_name"]
	highest_price=products[0]["price"]
	for product in products:
		if product["price"]>highest_price:
			highest_price=product["price"]
			expensive_product=product["product_name"]
	print("Highest price:",highest_price)
	print("Expensive product:",expensive_product)
	cheapest_product=""
	lowest_price=float("inf")
	for product in products:
		if product["price"]<lowest_price:
			lowest_price=product["price"]
			cheapest_product=product["product_name"]
	print("Lowest price:",lowest_price)
	print("Cheapest product:",cheapest_product)
def show_menu():
	print("1.Add product")
	print("2.Display all products")
	print("3.Search products by name")
	print("4.Update product price")
	print("5.Update product stock")
	print("6.Delete products")
	print("7.Total inventory value")
	print("8.Display products with low stock")
	print("9.Inventory report")
	print("10.Exit")
def main():
	print("Inventory Management System:")
	print("==========================")
	while True:
		show_menu()
		try:
			choice=int(input("Enter your choice:"))
			if choice<=0 or choice>10:
				print("Please enter correct choice!")
				continue
		except ValueError:
			print("Invalid Value!")
			continue
		if choice==1:
			add_product(products)
			save_products(products)
		elif choice==2:
			display_products(products)
		elif choice==3:
			search_product_by_name(products)
		elif choice==4:
			update_product_price(products)
			save_products(products)
		elif choice==5:
			update_product_stock(products)
			save_products(products)
		elif choice==6:
			delete_product(products)
			save_products(products)
		elif choice==7:
			total_inventory_value(products)
		elif choice==8:
			low_stock_products(products)
		elif choice==9:
			inventory_report(products)
		elif choice==10:
			print("Goodbye!")
			break
if __name__=="__main__":
	main()