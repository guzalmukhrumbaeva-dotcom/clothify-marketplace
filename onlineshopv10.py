# =====================================================================
# CLOTHIFY – Online Clothing Marketplace (Console Edition - v10)
# =====================================================================

def get_valid_int(prompt: str, min_val: int, max_val: int) -> int:
    # """Validates single integer input."""
    while True:
        text = input(prompt).strip()
        if text.isdigit():
            val = int(text)
            if min_val <= val <= max_val:
                return val
            print(f"!!! Please enter a number between {min_val} and {max_val}.")
        else:
            print("!!! Invalid input! Please enter a numeric choice.")


def get_valid_float(prompt: str, min_val: float = 0.0) -> float:
    # """Validates decimal inputs and strips '$' or ',' automatically."""
    while True:
        raw_text = input(prompt).strip()
        clean_text = raw_text.replace('$', '').replace(',', '').strip()
        if not clean_text:
            return 0.0
        try:
            val = float(clean_text)
            if val >= min_val:
                return val
            print(f"!!! Value must be at least ${min_val:.2f}.")
        except ValueError:
            print("!!! Invalid price! Enter numbers like 25.99, 29$, or $50.")


def get_valid_choices(prompt: str, min_val: int, max_val: int) -> list:
    # """Validates comma-separated multi-select inputs (e.g. '1, 3' or '101, 109')."""
    while True:
        raw_input = input(prompt).strip()
        if not raw_input:
            print("!- Input cannot be empty. -!")
            continue
        parts = raw_input.split(",")
        valid_nums = []
        is_valid = True
        for part in parts:
            part = part.strip()
            if part.isdigit():
                val = int(part)
                if min_val <= val <= max_val:
                    valid_nums.append(val)
                else:
                    is_valid = False
                    break
            else:
                is_valid = False
                break
        if is_valid and valid_nums:
            return list(dict.fromkeys(valid_nums))
        print(f"!--- Invalid choice(s)! Enter numbers between {min_val} and {max_val} separated by commas.---!")


# ---------------------------------------------------------------------
# OOP Classes
# ---------------------------------------------------------------------
class User:
    # """Base Class for all system users."""
    def __init__(self, name: str, email: str, password: str, initial_balance: float = 100.00):
        self.name = name
        self.email = email
        self.password=password
    def verify_password(self, input_password: str) -> bool:
        return self.password == input_password

class Buyer(User):
    # """Child Class representing a customer."""
    def __init__(self, name: str, email: str, password: str, initial_balance: float = 100.00):
        super().__init__(name, email, password)
        self.cart = []
        self.favorites = []
        self.my_orders = []
        self.wallet_balance = initial_balance

    def add_to_cart(self, item):
        self.cart.append(item)
        print(f"[+] Added '{item.name}' (${item.price:.2f}) to shopping cart!")

    def add_to_favorites(self, item):
        if item not in self.favorites:
            self.favorites.append(item)
            print(f"[*] Saved '{item.name}' to favorites!")
        else:
            print(f"[!] '{item.name}' is already in your favorites.")

    def top_up_wallet(self, amount: float):
        if amount > 0:
            self.wallet_balance += amount
            print(f"[$] Wallet topped up by ${amount:.2f}! Current Balance: ${self.wallet_balance:.2f}")

    def view_cart(self):
        if not self.cart:
            print("\n[--] Your shopping cart is empty.")
            return 0.0
        print("\n--- YOUR SHOPPING CART ---")
        total = 0.0
        for idx, item in enumerate(self.cart, 1):
            print(f"{idx}. {item.get_details()}")
            total += item.price
        print(f"-----------------------------\nTotal Price: ${total:.2f}")
        print(f"💳 Your Wallet Balance: ${self.wallet_balance:.2f}")
        return total


class Seller(User):
    # """Child Class representing a clothing seller."""
    def __init__(self, name: str, email: str, password: str, store_name: str):
        super().__init__(name, email, password)
        self.store_name = store_name


class Product:
    # """Base Class for marketplace items."""
    def __init__(self, product_id: int, name: str, price: float, seller_store: str):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.seller_store = seller_store


class ClothingItem(Product):
    # """Child Class specialized for clothing with multi-tag support."""
    def __init__(self, product_id: int, name: str, price: float, gender: list, 
                 season: list, size: str, color: str, quality: str, authenticity: str, 
                 seller_store: str = "Clothify Official"):
        super().__init__(product_id, name, price, seller_store)
        self.gender = gender if isinstance(gender, list) else [gender]
        self.season = season if isinstance(season, list) else [season]
        self.size = size
        self.color = color
        self.quality = quality
        self.authenticity = authenticity

    def get_details(self) -> str:
        gender_str = ", ".join(self.gender)
        season_str = ", ".join(self.season)
        return (f"[{self.product_id}] {self.name} | ${self.price:.2f} | Store: {self.seller_store} | "
                f"Target: {gender_str} | Season: {season_str} | Size: {self.size} | "
                f"Color: {self.color} | Quality: {self.quality} | [{self.authenticity}]")


class SpecialOrder:
    def __init__(self, order_id: int, buyer_name: str, buyer_email: str, gender: str, 
                 clothing_type: str, color: str, size: str, quality: str, max_budget: float):
        self.order_id = order_id
        self.buyer_name = buyer_name
        self.buyer_email = buyer_email
        self.gender = gender
        self.clothing_type = clothing_type
        self.color = color
        self.size = size
        self.quality = quality
        self.max_budget = max_budget

    def get_details(self) -> str:
        return (f"Request #{self.order_id} by {self.buyer_name} ({self.buyer_email}) | "
                f"Item: {self.gender} {self.clothing_type} | Color: {self.color} | "
                f"Size: {self.size} | Quality: {self.quality} | Max Budget: ${self.max_budget:.2f}")


class Review:
    def __init__(self, review_id: int, product_id: int, buyer_name: str, rating: int, comment: str):
        self.review_id = review_id
        self.product_id = product_id
        self.buyer_name = buyer_name
        self.rating = rating
        self.comment = comment

    def get_details(self) -> str:
        stars = "*" * self.rating
        return f"Review #{self.review_id} | [{stars} ({self.rating}/5)] by {self.buyer_name}: \"{self.comment}\""


# ---------------------------------------------------------------------
# Marketplace Manager
# ---------------------------------------------------------------------
class ClothifyMarketplace:
    # """Main System class managing catalog, orders, reviews, and transactions."""
    def __init__(self):
        self.catalog = []
        self.users= []
        self.system_orders = []
        self.special_orders = []
        self.reviews = []
        self._seed_initial_data()

    def _seed_initial_data(self):
        self.users.append(Buyer("Guzal", "buyer@clothify.com", "pass123", initial_balance=150.00))
        self.users.append(Seller("Zara Admin", "seller@zara.com", "seller123", store_name="Zara Store"))
        items = [
            ClothingItem(101, "Classic Winter Coat", 120.00, ["Women"], ["Winter"], "M", "Black", "Premium", "Original", "Zara Store"),
            ClothingItem(102, "Summer Floral Dress", 60.00, ["Women"], ["Summer"], "S", "Red", "Good", "Original", "H&M Official"),
            ClothingItem(103, "Versatile Leather Dress", 110.00, ["Women", "Kids"], ["Autumn", "Winter"], "M", "Black", "Premium", "Original", "Zara Store"),
            ClothingItem(104, "Spring Knit Cardigan", 40.00, ["Women"], ["Spring"], "M", "Pink", "Standard", "Replica", "FashionHub"),
            ClothingItem(105, "Summer Linen Shirt", 35.50, ["Men"], ["Summer"], "L", "White", "Good", "Original", "Nike Outlet"),
            ClothingItem(106, "Heavy Winter Leather Jacket", 180.00, ["Men"], ["Winter"], "XL", "Black", "Premium", "Original", "Zara Store"),
            ClothingItem(107, "All-Season Hoodie", 55.00, ["Men", "Kids"], ["Spring", "Autumn", "Winter"], "M", "Grey", "Good", "Original", "Nike Outlet"),
            ClothingItem(108, "Autumn Wool Sweater", 75.00, ["Men"], ["Autumn"], "L", "Navy", "Good", "Original", "H&M Official"),
            ClothingItem(109, "Kids Autumn Denim Jacket", 45.00, ["Kids"], ["Autumn"], "S", "Blue", "Standard", "Replica", "KidsZone"),
            ClothingItem(110, "Kids Summer T-Shirt Set", 25.00, ["Kids"], ["Summer"], "XS", "Yellow", "Good", "Original", "KidsZone"),
            ClothingItem(111, "Kids Winter Snowsuit", 85.00, ["Kids"], ["Winter"], "M", "Red", "Premium", "Original", "KidsZone"),
            ClothingItem(112, "Multi-Season Raincoat", 38.00, ["Kids", "Women"], ["Spring", "Autumn"], "S", "Green", "Standard", "Original", "KidsZone"),
            ClothingItem(113, "Winter Warm Hat", 20.00, ["Men", "Women"], ["Winter"], "Free Size", "Black", "Good", "Original", "FashionHub"),
        ]
        self.catalog.extend(items)

        self.reviews.append(Review(9001, 101, "Guzal", 5, "Extremely warm and high quality! Loved it."))
        self.reviews.append(Review(9002, 103, "Anna", 4, "Fits great for both me and my daughter."))

    def register_user(self, new_user: User) -> bool:
        for u in self.users:
            if u.email.lower() == new_user.email.lower():
                print(f"!!! Account with email'{new_user.name}' already exists!")
                return False
        self.users.append(new_user)
        print(f"** Account created successfully for '{new_user.name}'!**")
        return True
    def authenticate_user(self, email: str, password: str, user_type: type):
        for u in self.users:
            if isinstance(u, user_type) and u.email.lower() == email.lower():
                if u.verify_password(password):
                 print(f"** Authentication successful! Welcome back, {u.name}.**")
                 return u
                else:
                 print("[!] Incorrect password")
                 return None 
        print(f"[!] Account '{email}' not found. Please register first.")
        return None 
    
    def add_product(self, item: ClothingItem):
        self.catalog.append(item)
        print(f"*** Successfully published '{item.name}' for store '{item.seller_store}'! ***")

    def add_special_order(self, req: SpecialOrder):
        self.special_orders.append(req)
        print(f"\n[*] Special Order #{req.order_id} submitted! Sellers can view your request.")

    def add_review(self, review: Review):
        self.reviews.append(review)
        print(f"\n[*] Review #{review.review_id} submitted successfully! Thank you for your feedback.")

    def display_catalog(self, items_to_show=None):
        items = items_to_show if items_to_show is not None else self.catalog
        if not items:
            print("\n[!] No clothing items found matching your criteria.")
            return
        print("\n=================== CLOTHIFY CATALOG ===================")
        for item in items:
            print(item.get_details())
        print("========================================================\n")

    def display_product_reviews(self, p_id: int):
        item = self.get_item_by_id(p_id)
        if not item:
            print(f"[!] Product ID [{p_id}] not found.")
            return
        item_reviews = [r for r in self.reviews if r.product_id == p_id]
        print(f"\n=================== REVIEWS FOR '{item.name}' ===================")
        if not item_reviews:
            print("[!] No customer reviews yet for this product.")
        else:
            avg_rating = sum(r.rating for r in item_reviews) / len(item_reviews)
            print(f"[#] Average Rating: {avg_rating:.1f} / 5.0 ({len(item_reviews)} review(s))\n")
            for r in item_reviews:
                print(r.get_details())
        print("=================================================================\n")

    def display_seller_reviews(self, store_name: str):
        seller_pids = [i.product_id for i in self.catalog if i.seller_store.lower() == store_name.lower()]
        seller_reviews = [r for r in self.reviews if r.product_id in seller_pids]
        if not seller_reviews:
            print(f"\n[*] No customer reviews received yet for store '{store_name}'.")
            return
        print(f"\n=================== REVIEWS FOR STORE '{store_name.upper()}' ===================")
        for r in seller_reviews:
            item = self.get_item_by_id(r.product_id)
            item_name = item.name if item else f"Product #{r.product_id}"
            print(f"Product: '{item_name}' | {r.get_details()}")
        print("=================================================================================\n")

    def display_special_orders(self):
        if not self.special_orders:
            print("\n No pending Special Orders from buyers right now.")
            return
        print("\n=================== BUYER SPECIAL ORDERS ===================")
        for req in self.special_orders:
            print(req.get_details())
        print("============================================================\n")

    def display_seller_products(self, store_name: str, keyword: str = ""):
        seller_items = [item for item in self.catalog if item.seller_store.lower() == store_name.lower()]
        if keyword:
            seller_items = [item for item in seller_items if keyword.lower() in item.name.lower()]

        if not seller_items:
            print(f"\n[!] No store products found matching '{keyword}'." if keyword else f"\n🏪 Store '{store_name}' has no listed products yet.")
            return []
        print(f"\n=================== {store_name.upper()} INVENTORY ===================")
        for item in seller_items:
            print(item.get_details())
        print("========================================================\n")
        return seller_items

    def filter_catalog(self, keyword: str, selected_genders: list, selected_seasons: list, min_price: float, max_price: float):
        filtered = []
        for item in self.catalog:
            match_keyword = (not keyword) or (keyword.lower() in item.name.lower())
            match_gender = ("All" in selected_genders) or any(g in selected_genders for g in item.gender)
            match_season = ("All" in selected_seasons) or any(s in selected_seasons for s in item.season)
            match_min = (min_price == 0) or (item.price >= min_price)
            match_max = (max_price == 0) or (item.price <= max_price)

            if match_keyword and match_gender and match_season and match_min and match_max:
                filtered.append(item)
        return filtered

    def get_item_by_id(self, p_id: int):
        for item in self.catalog:
            if item.product_id == p_id:
                return item
        return None

    def remove_seller_products(self, product_ids: list, store_name: str):
        for p_id in product_ids:
            item = self.get_item_by_id(p_id)
            if item and item.seller_store.lower() == store_name.lower():
                self.catalog.remove(item)
                print(f"[-] Removed Product [{p_id}] '{item.name}' from inventory.")

    def process_checkout(self, buyer: Buyer):
        total = sum(i.price for i in buyer.cart)
        if buyer.wallet_balance < total:
            shortfall = total - buyer.wallet_balance
            print(f"\n[!] INSUFFICIENT BALANCE! Short by ${shortfall:.2f}.")
            ans = input("Top up wallet now? (y/n): ").strip().lower()
            if ans == 'y':
                top_up = get_valid_float(f"Enter deposit amount (Min ${shortfall:.2f}): ", shortfall)
                buyer.top_up_wallet(top_up)
            else:
                print("[!] Order paused.")
                return

        buyer.wallet_balance -= total
        for item in buyer.cart:
            order_record = {
                "order_id": len(self.system_orders) + 5001,
                "buyer_name": buyer.name,
                "buyer_email": buyer.email,
                "store_name": item.seller_store,
                "product_id": item.product_id,
                "item_name": item.name,
                "price": item.price,
                "status": "Active"
            }
            self.system_orders.append(order_record)
            buyer.my_orders.append(order_record)

        print(f"\n[*] Payment of ${total:.2f} successful! Remaining Balance: ${buyer.wallet_balance:.2f}")
        print("Your order has been placed!")
        buyer.cart.clear()

    def cancel_buyer_order(self, buyer: Buyer, order_id: int):
        target_order = None
        for o in buyer.my_orders:
            if o["order_id"] == order_id and o["status"] == "Active":
                target_order = o
                break
        
        if not target_order:
            print(f"[!] Order #{order_id} not found or already cancelled.")
            return

        target_order["status"] = "Cancelled"
        buyer.wallet_balance += target_order["price"]
        print(f"[*] Order #{order_id} ('{target_order['item_name']}') cancelled successfully!")
        print(f"[$] Refund of ${target_order['price']:.2f} credited back to your wallet. New Balance: ${buyer.wallet_balance:.2f}")

    def display_seller_orders(self, store_name: str):
        seller_orders = [o for o in self.system_orders if o["store_name"].lower() == store_name.lower()]
        if not seller_orders:
            print(f"\n No orders received yet for store '{store_name}'.")
            return
        print(f"\n=================== ORDERS FOR {store_name.upper()} ===================")
        total_rev = 0.0
        for o in seller_orders:
            status_tag = f"[{o['status']}]" if o['status'] == "Active" else "![CANCELLED]!"
            print(f"Order #{o['order_id']} | Buyer: {o['buyer_name']} | Item: {o['item_name']} | ${o['price']:.2f} | Status: {status_tag}")
            if o['status'] == "Active":
                total_rev += o['price']
        print("================================================================================")
        print(f"[$] Active Store Revenue: ${total_rev:.2f}\n")


# ---------------------------------------------------------------------
# Helper Flow Functions
# ---------------------------------------------------------------------
def create_special_order_flow(marketplace: ClothifyMarketplace, buyer: Buyer, default_type: str = ""):
    print("\n--- PLACE A SPECIAL ORDER REQUEST ---")
    print("Categories: 1. Men | 2. Women | 3. Kids")
    g_opt = get_valid_int("Select Target Category (1-3): ", 1, 3)
    gender = ["Men", "Women", "Kids"][g_opt - 1]

    prompt_msg = f"Enter Type of Clothing [Default: '{default_type}']: " if default_type else "Enter Type of Clothing (e.g. Silk Dress, Hat, Boots): "
    c_type_input = input(prompt_msg).strip()
    clothing_type = c_type_input if c_type_input else (default_type if default_type else "Custom Clothing")

    color = input("Enter Preferred Color: ").strip().capitalize()
    size = input("Enter Preferred Size (XS, S, M, L, XL, Free Size): ").strip().upper()
    
    q_opt = get_valid_int("Preferred Quality (1. Premium | 2. Good | 3. Standard): ", 1, 3)
    quality = ["Premium", "Good", "Standard"][q_opt - 1]

    budget = get_valid_float("Enter Maximum Budget ($): ", 1.0)

    order_id = len(marketplace.special_orders) + 8001
    req = SpecialOrder(order_id, buyer.name, buyer.email, gender, clothing_type, color, size, quality, budget)
    marketplace.add_special_order(req)


def write_review_flow(marketplace: ClothifyMarketplace, buyer: Buyer):
    if not buyer.my_orders:
        print("\n[!] You need to purchase an item before you can write a review.")
        return
    
    print("\n--- [***] WRITE A PRODUCT REVIEW ---")
    for idx, o in enumerate(buyer.my_orders, 1):
        print(f"{idx}. Order #{o['order_id']} - {o['item_name']} (Product ID: {o['product_id']})")
    
    sel_idx = get_valid_int("Select order item to review: ", 1, len(buyer.my_orders))
    selected_order = buyer.my_orders[sel_idx - 1]

    rating = get_valid_int("Enter Rating (1 to 5 stars): ", 1, 5)
    comment = input("Write your review comment: ").strip()

    rev_id = len(marketplace.reviews) + 9001
    rev = Review(rev_id, selected_order["product_id"], buyer.name, rating, comment)
    marketplace.add_review(rev)


# ---------------------------------------------------------------------
# Main Execution Loop
# ---------------------------------------------------------------------
def main():
    marketplace = ClothifyMarketplace()
    current_user = None

    print("=======================================================")
    print("   WELCOME TO CLOTHIFY – ONLINE CLOTHING MARKETPLACE   ")
    print("=======================================================")

    while True:
        # GUEST MENU
        if current_user is None:
            print("\n--- GUEST MAIN MENU ---")
            print("1. Buyer Portal (Login / Register)")
            print("2. Seller Portal (Login / Register)")
            print("3. Browse Catalog as Guest")
            print("4. Exit Application")
            
            choice = get_valid_int("Enter choice (1-4): ", 1, 4)
            if choice == 1:
                print("\n--- BUYER PORTAL ---")
                print("1. Login to Account")
                print("2. Register New Account")
                print("3 Back to Main Menu")
                b_choice = get_valid_int("Select choice (1-3): ", 1, 3)

                if b_choice == 1:
                    print("\n--- BUYER LOGIN ---")
                    email = input("Enter Email (e.g. buyer@clothify.com): ").strip()
                    password = input("Enter Password (e.g. pass123): ").strip()
                    current_user = marketplace.authenticate_user(email, password, Buyer)
                elif b_choice == 2:
                    print("\n--- BUYER REGISTRATION ---")
                    name = input("Enter your name: ").strip()
                    email = input("Enter your email: ").strip()
                    password = input("Create a password: ").strip()
                    new_buyer = Buyer(name, email, password, initial_balance=100.00)
                    if marketplace.register_user(new_buyer):
                        current_user = new_buyer
                    elif b_choice == 3:
                        continue
                
                
            elif choice == 2:
                print("\n--- SELLER PORTAL ---")
                print("1. Login to Store")
                print("2. Register New Store")
                print("3 Back to Main Menu")
                s_choice = get_valid_int("Select choice (1-3): ", 1, 3)
                if s_choice == 1:
                    print("\n--- SELLER LOGIN ---")
                    email = input("Enter Seller Email (e.g. seller@zara.com): ").strip()
                    password = input("Enter Password (e.g. seller123): ").strip()
                    current_user = marketplace.authenticate_user(email, password, Seller)
                elif s_choice == 2:
                    print("\n--- SELLER REGISTRATION --- ")
                    name = input("Enter your name: ").strip()
                    email = input("Enter your email: ").strip()
                    password = input("Create a password: ").strip()
                    store = input("Enter Store Name: ").strip()
                    new_seller = Seller(name, email, password, store)
                    if marketplace.register_user(new_seller):
                        current_user = new_seller
            elif choice == 3:
                marketplace.display_catalog()
            elif choice == 4:
                print("\nThank you for visiting CLOTHIFY! Goodbye.")
                break

        # BUYER DASHBOARD
        elif isinstance(current_user, Buyer):
            print(f"\n--- BUYER MENU ({current_user.name}) | Wallet: ${current_user.wallet_balance:.2f} ---")
            print("1. Search & Browse Catalog (Keyword + Multi-Filter)")
            print("2. View Shopping Cart & Checkout")
            print("3. Manage My Placed Orders (View / Cancel Order / Write Review)")
            print("4. View & Manage Saved Favorites")
            print("5. Place a Special Order Request")
            print("6. View Wallet & Deposit Funds")
            print("7. Logout")

            choice = get_valid_int("Enter choice (1-7): ", 1, 7)

            # Option 1: Keyword Search & Multi-Filter Catalog
            if choice == 1:
                print("\n--- SEARCH & MULTI-FILTER OPTIONS ---")
                print("1. View Entire Catalog (All Items)")
                print("2. Apply Keyword & Multi-Filter Search")
                print("3. Back to Buyer Menu")
                s_opt = get_valid_int("Select option (1-3): ", 1, 3)

                if s_opt ==1:
                    results = marketplace.catalog
                    marketplace.display_catalog(results)
                elif s_opt == 2:
                    keyword = input("Enter keyword search (e.g. 'hat', 'coat', 'dress' or press Enter to skip): ").strip()
                    print("\nCategories: 1. Men | 2. Women | 3. Kids | 4. All")
                    c_choices = get_valid_choices("Select Category(ies): ", 1, 4)
                    gender_map = {1: "Men", 2: "Women", 3: "Kids", 4: "All"}
                    selected_genders = [gender_map[c] for c in c_choices]

                    print("\nSeasons: 1. Spring | 2. Summer | 3. Autumn | 4. Winter | 5. All")
                    s_choices = get_valid_choices("Select Season(s): ", 1, 5)
                    season_map = {1: "Spring", 2: "Summer", 3: "Autumn", 4: "Winter", 5: "All"}
                    selected_seasons = [season_map[s] for s in s_choices]

                    min_p = get_valid_float("Enter Min Price ($): ", 0.0)
                    max_p = get_valid_float("Enter Max Price ($): ", 0.0)

                    results = marketplace.filter_catalog(keyword, selected_genders, selected_seasons, min_p, max_p)
                    marketplace.display_catalog(results)
                elif s_opt == 3:
                    continue

                if s_opt in (1, 2) and results:
                    print("Actions:")
                    print("1. Add item(s) to Cart ONLY")
                    print("2. Save item(s) to Favorites ONLY")
                    print("3. Add item(s) to BOTH Cart and Favorites")
                    print("4. View Reviews & Ratings for a Product")
                    print("5. Back to Menu")
                    act = get_valid_int("Select action (1-5): ", 1, 5)
                    
                    if act in (1, 2, 3):
                        p_ids = get_valid_choices("Enter Product ID(s): ", 100, 999)
                        for item_id in p_ids:
                            selected_item = marketplace.get_item_by_id(item_id)
                            if selected_item:
                                if act == 1:
                                    current_user.add_to_cart(selected_item)
                                elif act == 2:
                                    current_user.add_to_favorites(selected_item)
                                elif act == 3:
                                    current_user.add_to_cart(selected_item)
                                    current_user.add_to_favorites(selected_item)
                            else:
                                print(f"[!] Product ID {item_id} not found.")
                    elif act == 4:
                        p_id = get_valid_int("Enter Product ID to view reviews: ", 100, 999)
                        marketplace.display_product_reviews(p_id)
                else:
                    prompt_msg = f"\n No items matching '{keyword}' found! Place a Special Order for Sellers? (y/n): " if keyword else "\n Product not found in shop! Place a Special Order for Sellers? (y/n): "
                    ans = input(prompt_msg).strip().lower()
                    if ans == 'y':
                        create_special_order_flow(marketplace, current_user, default_type=keyword)

            # Option 2: Cart Management & Checkout
            elif choice == 2:
                total = current_user.view_cart()
                if total > 0:
                    print("\nActions: 1. Proceed to Checkout | 2. Remove Item from Cart | 3. Clear Entire Cart | 4. Back")
                    cart_act = get_valid_int("Select choice (1-4): ", 1, 4)
                    if cart_act == 1:
                        marketplace.process_checkout(current_user)
                    elif cart_act == 2:
                        rem_idx = get_valid_int("Enter Item number to remove from cart: ", 1, len(current_user.cart))
                        removed = current_user.cart.pop(rem_idx - 1)
                        print(f"[!] Removed '{removed.name}' from cart.")
                    elif cart_act == 3:
                        current_user.cart.clear()
                        print("[!] Shopping cart cleared.")

            # Option 3: Manage Placed Orders & Leave Reviews
            elif choice == 3:
                if not current_user.my_orders:
                    print("\n You have not placed any orders yet.")
                else:
                    print("\n=================== MY ORDERS ===================")
                    for o in current_user.my_orders:
                        status_str = "[+] Active" if o["status"] == "Active" else "[-] Cancelled"
                        print(f"Order #{o['order_id']} | Item: {o['item_name']} | Price: ${o['price']:.2f} | Status: {status_str}")
                    print("=================================================")
                    
                    print("\nActions: 1. Cancel an Active Order | 2. Write a Product Review | 3. Back")
                    o_act = get_valid_int("Select choice (1-3): ", 1, 3)
                    if o_act == 1:
                        cancel_id = get_valid_int("Enter Order ID to cancel: ", 5000, 9999)
                        marketplace.cancel_buyer_order(current_user, cancel_id)
                    elif o_act == 2:
                        write_review_flow(marketplace, current_user)

            # Option 4: Favorites Management
            elif choice == 4:
                if not current_user.favorites:
                    print("\n[*] Favorites list is empty.")
                else:
                    print("\n--- [*] SAVED FAVORITES ---")
                    for idx, item in enumerate(current_user.favorites, 1):
                        print(f"{idx}. {item.get_details()}")
                    
                    print("\nActions: 1. Add Favorite Item to Cart | 2. Remove Item from Favorites | 3. Back")
                    fav_act = get_valid_int("Select choice (1-3): ", 1, 3)
                    if fav_act == 1:
                        fav_idx = get_valid_int("Enter item number: ", 1, len(current_user.favorites))
                        current_user.add_to_cart(current_user.favorites[fav_idx - 1])
                    elif fav_act == 2:
                        fav_idx = get_valid_int("Enter item number to remove: ", 1, len(current_user.favorites))
                        removed = current_user.favorites.pop(fav_idx - 1)
                        print(f"[!] Removed '{removed.name}' from favorites.")

            # Option 5: Special Order Creation
            elif choice == 5:
                create_special_order_flow(marketplace, current_user)

            # Option 6: Wallet Top-Up (WITH BACK FUNCTION)
            elif choice == 6:
                print(f"\n Current Wallet Balance: ${current_user.wallet_balance:.2f}")
                print("Actions: 1. Deposit Funds to Wallet | 2. Back to Buyer Menu")
                w_choice = get_valid_int("Select choice (1-2): ", 1, 2)
                
                if w_choice == 1:
                    deposit = get_valid_float("Enter amount to deposit ($) (or enter 0 to cancel/go back): ", 0.0)
                    if deposit > 0:
                        current_user.top_up_wallet(deposit)
                    else:
                        print("[!] Deposit cancelled. Returning to Buyer Menu.")

            # Option 7: Logout
            elif choice == 7:
                current_user = None
                print("--Logged out successfully.--")

        # SELLER DASHBOARD
        elif isinstance(current_user, Seller):
            print(f"\n--- SELLER DASHBOARD ({current_user.store_name}) ---")
            print("1. Upload New Clothing Item(s) [Multi-Tag Support]")
            print("2. View Store Products (With Keyword Search)")
            print("3. Edit Product Price")
            print("4. Remove / Delete Product(s)")
            print("5. View Received Orders & Total Sales")
            print("6. View Customer Ratings & Product Reviews")
            print("7. View Buyer Special Orders (Customer Requests)")
            print("8. Search & Browse Full Marketplace Catalog")
            print("9. Logout")

            choice = get_valid_int("Enter choice (1-9): ", 1, 9)

            if choice == 1:
                adding_items = True
                while adding_items:
                    print(f"\n--- UPLOADING NEW ITEM FOR '{current_user.store_name}' ---")
                    name = input("Enter Product Name (e.g. Leather Dress, Winter Hat): ").strip()
                    price = get_valid_float("Enter Price ($): ", 0.01)

                    print("\nTarget Categories: 1. Men | 2. Women | 3. Kids")
                    g_choices = get_valid_choices("Select Category(ies): ", 1, 3)
                    gender_map = {1: "Men", 2: "Women", 3: "Kids"}
                    genders = [gender_map[g] for g in g_choices]

                    print("\nSeasons: 1. Spring | 2. Summer | 3. Autumn | 4. Winter")
                    s_choices = get_valid_choices("Select Season(s): ", 1, 4)
                    season_map = {1: "Spring", 2: "Summer", 3: "Autumn", 4: "Winter"}
                    seasons = [season_map[s] for s in s_choices]

                    size = input("Enter Size(s) (e.g. S, M, L, Free Size): ").strip().upper()
                    color = input("Enter Color: ").strip().capitalize()
                    
                    q_opt = get_valid_int("Quality (1. Premium | 2. Good | 3. Standard): ", 1, 3)
                    quality = ["Premium", "Good", "Standard"][q_opt - 1]

                    a_opt = get_valid_int("Authenticity (1. Original | 2. Replica): ", 1, 2)
                    authenticity = ["Original", "Replica"][a_opt - 1]

                    new_id = max([i.product_id for i in marketplace.catalog], default=100) + 1
                    new_item = ClothingItem(new_id, name, price, genders, seasons, size, color, quality, authenticity, current_user.store_name)
                    marketplace.add_product(new_item)

                    more = input("\n[+] Upload another item? (y/n): ").strip().lower()
                    if more != 'y':
                        adding_items = False

            elif choice == 2:
                print("\n--- STORE INVENTORY VIEW ---")
                print("1. View All Store Items")
                print("2. Search Store Items by Keyword")
                print("3. Back to Seller Dashboard")
                s_opt = get_valid_int("Select option (1-3): ", 1, 3)
                if s_opt == 1:
                    marketplace.display_seller_products(current_user.store_name, )
                elif s_opt == 2:
                    kw = input("Enter keyword to search store items (or press Enter to view all): ").strip()
                    marketplace.display_seller_products(current_user.store_name, keyword=kw)
                elif s_opt == 3:
                    continue

            elif choice == 3:
                my_items = marketplace.display_seller_products(current_user.store_name)
                if my_items:
                    p_id = get_valid_int("Enter Product ID to edit price: ", 100, 999)
                    item = marketplace.get_item_by_id(p_id)
                    if item and item.seller_store.lower() == current_user.store_name.lower():
                        new_price = get_valid_float(f"Enter new price for '{item.name}': ", 0.01)
                        item.price = new_price
                        print(f"[+$+] Price updated to ${item.price:.2f}!")

            elif choice == 4:
                my_items = marketplace.display_seller_products(current_user.store_name)
                if my_items:
                    p_ids = get_valid_choices("Enter Product ID(s) to remove: ", 100, 999)
                    marketplace.remove_seller_products(p_ids, current_user.store_name)

            elif choice == 5:
                marketplace.display_seller_orders(current_user.store_name)

            elif choice == 6:
                marketplace.display_seller_reviews(current_user.store_name)

            elif choice == 7:
                marketplace.display_special_orders()

            elif choice == 8:
                print("\n--- MARKETPLACE SEARCH FOR SELLERS ---")
                print("1. View Entire Marketplace Catalog")
                print("2. Search Catalog by Keyword")
                print("3. Back to Seller Dashboard")

                s_opt = get_valid_int("Select option (1-3): ", 1, 3)
                if s_opt == 1:
                    marketplace.display_catolog()
                elif s_opt == 2:
                    kw = input("Enter search keyword (or press Enter for all): ").strip()
                    results = marketplace.filter_catalog(kw, ["All"], ["All"], 0.0, 0.0)
                    marketplace.display_catalog(results)
                elif s_opt == 3:
                    continue

            elif choice == 9:
                current_user = None
                print("---Logged out successfully.---")


if __name__ == "__main__":
     main()
