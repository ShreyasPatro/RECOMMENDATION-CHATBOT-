import pandas as pd
import requests
import time
from typing import Dict, List, Tuple, Optional

class ProductTransparencyAdvisor:
    def __init__(self, excel_file: str):
        """Initialize the Product Transparency Advisor"""
        self.df = pd.read_excel(excel_file)
        self.user_profile = {}
        self.conversation_history = []
        self.medicine_db = self.load_medicine_database()
        
    def load_medicine_database(self) -> Dict:
        """Load medicine database"""
        return {
            "paracetamol": {
                "name": "Paracetamol",
                "purpose": "Fever reducer, pain reliever",
                "ingredients": "Paracetamol 500mg or 650mg",
                "sideEffects": "Rare: rash, liver toxicity in overdose",
                "warnings": "Avoid excess use, especially with liver conditions",
                "interactions": "Alcohol, anti-seizure drugs",
                "age": "Safe for children (dose-dependent)",
                "pregnancy": "Generally safe",
                "diabetes": "Safe",
                "trust": ["WHO-GMP", "Widely used globally"],
                "alternatives": ["Crocin 650", "Dolo 650", "Calpol"],
                "brands": ["Dolo", "Crocin", "Calpol"]
            },
            "cetirizine": {
                "name": "Cetirizine",
                "purpose": "Anti-allergy for cold, sneezing, hives",
                "ingredients": "Cetirizine 10mg",
                "sideEffects": "Drowsiness, dry mouth",
                "warnings": "Avoid driving, not for infants",
                "interactions": "Alcohol, sedatives",
                "age": "Not for children under 6",
                "pregnancy": "Consult doctor",
                "diabetes": "Safe",
                "trust": ["OTC antihistamine", "WHO-GMP"],
                "alternatives": ["Levocetirizine", "Loratadine"],
                "brands": ["Cetzine", "Zyrtec"]
            },
            "dolo_650": {
                "name": "Dolo 650",
                "purpose": "Fever and pain relief",
                "ingredients": "Paracetamol 650mg",
                "sideEffects": "Rare: liver strain in overdose",
                "warnings": "Avoid alcohol, liver disease caution",
                "interactions": "Alcohol, other paracetamol drugs",
                "age": "Safe above 12 years",
                "pregnancy": "Generally safe",
                "diabetes": "Safe",
                "trust": ["Doctor recommended", "GMP certified"],
                "alternatives": ["Calpol 650", "Crocin 650"],
                "brands": ["Dolo", "Micro Labs"]
            },
            "pantoprazole": {
                "name": "Pantoprazole",
                "purpose": "Reduces stomach acid, treats GERD",
                "ingredients": "Pantoprazole 40mg",
                "sideEffects": "Headache, nausea, flatulence",
                "warnings": "Avoid long-term use without doctor",
                "interactions": "Antiretrovirals, antifungals, iron",
                "age": "Safe above 12",
                "pregnancy": "Consult doctor",
                "diabetes": "Safe",
                "trust": ["Rx/OTC acid reducer"],
                "alternatives": ["Omeprazole", "Esomeprazole"],
                "brands": ["Pantocid", "Pan 40"]
            },
            "ibuprofen": {
                "name": "Ibuprofen",
                "purpose": "Fever, headache, body pain",
                "ingredients": "Ibuprofen 400mg",
                "sideEffects": "Acidity, dizziness",
                "warnings": "Avoid in ulcers, kidney disease",
                "interactions": "NSAIDs, alcohol",
                "age": "Above 12 years",
                "pregnancy": "Avoid in 3rd trimester",
                "diabetes": "Safe with food",
                "trust": ["WHO essential medicine"],
                "alternatives": ["Paracetamol", "Diclofenac"],
                "brands": ["Brufen", "Ibugesic"]
            }
        }
        
    def print_slow(self, text: str, delay: float = 0.03):
        """Print text with typing effect"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()
        
    def get_user_input(self, prompt: str = "") -> str:
        """Get user input with a prompt"""
        if prompt:
            print(f"\n{prompt}")
        return input("You: ").strip()
    
    def welcome_message(self):
        """Display welcome message"""
        print("\n" + "="*70)
        self.print_slow("👋 Welcome to the Product Transparency Advisor!")
        print("="*70)
        self.print_slow("\nLet's get started by understanding you a bit better.")
        time.sleep(0.5)
        
    # ===== STEP 1: Basic Profile Setup =====
    def collect_basic_profile(self):
        """Collect user's basic profile information"""
        self.print_slow("\n📋 Basic Profile Setup")
        print("-" * 50)
        
        # Name
        self.print_slow("\nBot: What's your full name?")
        self.user_profile['name'] = self.get_user_input()
        
        # Age
        self.print_slow(f"\nBot: Nice to meet you, {self.user_profile['name']}! How old are you?")
        self.user_profile['age'] = self.get_user_input()
        
        # Nationality
        self.print_slow("\nBot: What's your nationality?")
        self.user_profile['nationality'] = self.get_user_input()
        
        # Region/City
        self.print_slow("\nBot: Which region or city do you currently live in?")
        self.user_profile['region'] = self.get_user_input()
        
        # Gender (optional)
        self.print_slow("\nBot: What's your gender? (optional - you can skip)")
        self.user_profile['gender'] = self.get_user_input()
        
        # Diagnosed diseases
        self.print_slow("\nBot: Do you have any diagnosed diseases? (Yes/No)")
        response = self.get_user_input().lower()
        if 'yes' in response:
            self.print_slow("\nBot: Could you please list them?")
            self.user_profile['diseases'] = self.get_user_input()
        else:
            self.user_profile['diseases'] = "None"
        
        # Chronic illnesses
        self.print_slow("\nBot: Do you have any chronic illnesses (like diabetes, thyroid, asthma, etc.)? (Yes/No)")
        response = self.get_user_input().lower()
        if 'yes' in response:
            self.print_slow("\nBot: Please specify.")
            self.user_profile['chronic_illnesses'] = self.get_user_input()
        else:
            self.user_profile['chronic_illnesses'] = "None"
        
        # Allergens
        self.print_slow("\nBot: Do you have any known allergens? (like peanuts, fragrance, gluten, paraben, etc.)")
        self.user_profile['allergens'] = self.get_user_input()
        
        # Dietary/Lifestyle preferences
        self.print_slow("\nBot: Do you follow any dietary or lifestyle preferences? (Vegan, Halal, Gluten-free, etc.)")
        self.user_profile['dietary_preferences'] = self.get_user_input()
        
        # Regional bans
        self.print_slow("\nBot: Would you like your recommendations to exclude ingredients banned in your region? (Yes/No)")
        self.user_profile['exclude_banned'] = self.get_user_input().lower()
        
    # ===== STEP 2: Category Selection =====
    def select_category(self) -> str:
        """Ask user to select product category"""
        self.print_slow("\n\n🎯 Now tell me — what kind of product would you like to explore first?")
        print("\n  1️⃣ Food & Beverages")
        print("  2️⃣ Cosmetics & Personal Care")
        print("  3️⃣ Medicine & Healthcare")
        
        choice = self.get_user_input("\nEnter your choice (1/2/3):")
        
        category_map = {
            '1': 'food',
            '2': 'cosmetics',
            '3': 'medicine'
        }
        
        return category_map.get(choice, 'cosmetics')
    
    # ===== COSMETICS Flow =====
    def collect_cosmetics_preferences(self):
        """Collect cosmetics-specific preferences"""
        self.print_slow("\n💄 Got it! You're exploring cosmetics. Let's tailor this for you.")
        
        # Type of cosmetic
        self.print_slow("\nBot: What kind of cosmetic are you currently interested in?")
        print("  1. Skin care\n  2. Hair care\n  3. Makeup\n  4. Fragrance")
        choice = self.get_user_input("Enter number:")
        cosmetic_types = {
            '1': 'Skin care', '2': 'Hair care', '3': 'Makeup', '4': 'Fragrance'
        }
        self.user_profile['cosmetic_type'] = cosmetic_types.get(choice, 'Skin care')
        
        # Skin type
        self.print_slow("\nBot: What's your skin type?")
        print("  1. Oily\n  2. Dry\n  3. Combination\n  4. Sensitive\n  5. Normal")
        choice = self.get_user_input("Enter number:")
        skin_types = {
            '1': 'Oily', '2': 'Dry', '3': 'Combination', '4': 'Sensitive', '5': 'Normal'
        }
        self.user_profile['skin_type'] = skin_types.get(choice, 'Normal')
        
        # Hair type
        self.print_slow("\nBot: What's your hair type?")
        print("  1. Straight\n  2. Curly\n  3. Wavy\n  4. Coily")
        choice = self.get_user_input("Enter number:")
        hair_types = {
            '1': 'Straight', '2': 'Curly', '3': 'Wavy', '4': 'Coily'
        }
        self.user_profile['hair_type'] = hair_types.get(choice, 'Straight')
        
        # Concerns
        self.print_slow("\nBot: Do you have any specific skin or hair concerns?")
        print("  (e.g., Acne, Dandruff, Hair fall, Pigmentation)")
        self.user_profile['concerns'] = self.get_user_input()
        
        # Price range
        self.print_slow("\nBot: What price range are you comfortable with?")
        print("  1. ₹0–500\n  2. ₹500–1000\n  3. ₹1000+")
        choice = self.get_user_input("Enter number:")
        price_ranges = {
            '1': '₹0–500', '2': '₹500–1000', '3': '₹1000+'
        }
        self.user_profile['price_range'] = price_ranges.get(choice, '₹500–1000')
        
        # Dermatologist tested
        self.print_slow("\nBot: Would you like only dermatologist-tested or clinically approved products? (Yes/No)")
        self.user_profile['derma_tested'] = self.get_user_input().lower()
        
        # Vegan/Cruelty-free
        self.print_slow("\nBot: Do you want only vegan, cruelty-free, or organic options?")
        print("  (You can select multiple: vegan, cruelty-free, organic, or 'no preference')")
        self.user_profile['ethical_preference'] = self.get_user_input()
        
        # Brand preference
        self.print_slow("\nBot: Do you prefer local or international brands?")
        self.user_profile['brand_preference'] = self.get_user_input()
        
        # Ingredient transparency
        self.print_slow("\nBot: Would you like ingredient transparency reports for every product? (Yes/No)")
        self.user_profile['transparency_reports'] = self.get_user_input().lower()
        
        # Specific product search
        self.print_slow("\nBot: Would you like me to recommend your perfect beauty product based on all your details and budget? (Yes/No)")
        response = self.get_user_input().lower()
        if 'yes' in response:
            self.ask_specific_cosmetic_needs()
    
    def ask_specific_cosmetic_needs(self):
        """Ask specific cosmetic product needs"""
        self.print_slow("\nBot: Perfect! Are you looking for something specific right now?")
        print("  (e.g., moisturizer, shampoo, sunscreen, serum)")
        self.user_profile['specific_product'] = self.get_user_input()
        
        self.print_slow("\nBot: Any specific outcome you want?")
        print("  (e.g., glowing skin, hair growth, dandruff control, acne-free skin)")
        self.user_profile['desired_outcome'] = self.get_user_input()
        
        self.print_slow("\nBot: How soon do you plan to buy it?")
        print("  1. Today\n  2. This week\n  3. Just exploring")
        self.user_profile['purchase_timeline'] = self.get_user_input()
        
        self.print_slow("\nBot: Would you like to compare ingredient safety ratings for similar products? (Yes/No)")
        self.user_profile['compare_safety'] = self.get_user_input().lower()
    
    # ===== FOOD Flow =====
    def collect_food_preferences(self):
        """Collect food-specific preferences"""
        self.print_slow("\n🥗 Yum! You've chosen food and beverages. Let's customize it for you.")
        
        # Type of food
        self.print_slow("\nBot: What type of food are you looking for?")
        print("  1. Snacks\n  2. Beverages\n  3. Packaged food\n  4. Supplements")
        choice = self.get_user_input("Enter number:")
        food_types = {
            '1': 'Snacks', '2': 'Beverages', '3': 'Packaged food', '4': 'Supplements'
        }
        self.user_profile['food_type'] = food_types.get(choice, 'Snacks')
        
        # Special diet
        self.print_slow("\nBot: Do you follow any special diet?")
        print("  (Vegan, Keto, Gluten-free, Vegetarian, Non-veg)")
        self.user_profile['diet_type'] = self.get_user_input()
        
        # Ingredients to avoid
        self.print_slow("\nBot: Are there any ingredients you want to avoid?")
        print("  (Sugar, lactose, MSG, palm oil, etc.)")
        self.user_profile['avoid_ingredients'] = self.get_user_input()
        
        # Price range
        self.print_slow("\nBot: What's your preferred price range per item?")
        print("  1. ₹0–100\n  2. ₹100–300\n  3. ₹300+")
        choice = self.get_user_input("Enter number:")
        price_ranges = {
            '1': '₹0–100', '2': '₹100–300', '3': '₹300+'
        }
        self.user_profile['food_price_range'] = price_ranges.get(choice, '₹100–300')
        
        # Organic preference
        self.print_slow("\nBot: Do you prefer organic or locally sourced food? (Yes/No)")
        self.user_profile['organic_preference'] = self.get_user_input().lower()
        
        # Sustainability
        self.print_slow("\nBot: Would you like to see sustainability or environmental impact ratings? (Yes/No)")
        self.user_profile['sustainability'] = self.get_user_input().lower()
        
        # Brand preferences
        self.print_slow("\nBot: Do you have any favorite brands or ones you'd like to avoid?")
        self.user_profile['food_brands'] = self.get_user_input()
        
        # Purchase frequency
        self.print_slow("\nBot: How often do you buy packaged food?")
        print("  1. Weekly\n  2. Monthly\n  3. Occasionally")
        self.user_profile['purchase_frequency'] = self.get_user_input()
        
        # Healthier substitutes
        self.print_slow("\nBot: Would you like to receive healthier substitutes for your favorite foods? (Yes/No)")
        self.user_profile['healthier_substitutes'] = self.get_user_input().lower()
        
        # Specific recommendation
        self.print_slow("\nBot: Would you like me to recommend the best and safest food products based on your allergies and budget? (Yes/No)")
        response = self.get_user_input().lower()
        if 'yes' in response:
            self.ask_specific_food_needs()
    
    def ask_specific_food_needs(self):
        """Ask specific food product needs"""
        self.print_slow("\nBot: What type of food do you need right now?")
        print("  (e.g., breakfast cereal, snacks, protein drink, etc.)")
        self.user_profile['specific_food'] = self.get_user_input()
        
        self.print_slow("\nBot: Do you prefer sweet, salty, or spicy products?")
        self.user_profile['taste_preference'] = self.get_user_input()
        
        self.print_slow("\nBot: Are you looking for ready-to-eat, instant, or fresh items?")
        self.user_profile['food_format'] = self.get_user_input()
        
        self.print_slow("\nBot: Do you care more about taste, nutrition, or price?")
        self.user_profile['food_priority'] = self.get_user_input()
    
    # ===== MEDICINE Flow =====
    def collect_medicine_preferences(self):
        """Collect medicine-specific preferences"""
        self.print_slow("\n💊 Understood! You're exploring medicine and healthcare.")
        
        # Type of medicine
        self.print_slow("\nBot: What kind of medicine are you looking for?")
        print("  1. OTC (Over-the-counter)\n  2. Prescription\n  3. Supplements\n  4. Herbal")
        choice = self.get_user_input("Enter number:")
        medicine_types = {
            '1': 'OTC', '2': 'Prescription', '3': 'Supplements', '4': 'Herbal'
        }
        self.user_profile['medicine_type'] = medicine_types.get(choice, 'OTC')
        
        # Under treatment
        self.print_slow("\nBot: Are you currently under any treatment? (Yes/No)")
        response = self.get_user_input().lower()
        if 'yes' in response:
            self.print_slow("\nBot: Could you share the medication name(s)?")
            self.user_profile['current_medications'] = self.get_user_input()
        else:
            self.user_profile['current_medications'] = "None"
        
        # Drug allergies
        self.print_slow("\nBot: Do you have any drug allergies? (e.g., penicillin, sulfa)")
        self.user_profile['drug_allergies'] = self.get_user_input()
        
        # Generic alternatives
        self.print_slow("\nBot: Would you like generic medicine alternatives to save cost? (Yes/No)")
        self.user_profile['generic_preference'] = self.get_user_input().lower()
        
        # Budget
        self.print_slow("\nBot: What's your budget per product?")
        print("  1. ₹0–200\n  2. ₹200–500\n  3. ₹500+")
        choice = self.get_user_input("Enter number:")
        price_ranges = {
            '1': '₹0–200', '2': '₹200–500', '3': '₹500+'
        }
        self.user_profile['medicine_budget'] = price_ranges.get(choice, '₹200–500')
        
        # FDA/Doctor approved
        self.print_slow("\nBot: Would you like doctor-approved or FDA-certified options only? (Yes/No)")
        self.user_profile['certified_only'] = self.get_user_input().lower()
        
        # Herbal preference
        self.print_slow("\nBot: Do you prefer herbal or natural medicines? (Yes/No)")
        self.user_profile['herbal_preference'] = self.get_user_input().lower()
        
        # Online pharmacy
        self.print_slow("\nBot: Are you comfortable purchasing from online pharmacies? (Yes/No)")
        self.user_profile['online_pharmacy'] = self.get_user_input().lower()
        
        # Interaction alerts
        self.print_slow("\nBot: Would you like to receive alerts for interactions with your ongoing medicines? (Yes/No)")
        self.user_profile['interaction_alerts'] = self.get_user_input().lower()
        
        # Personalized suggestion
        self.print_slow("\nBot: Would you like a personalized medicine suggestion that's safe for your condition and budget? (Yes/No)")
        response = self.get_user_input().lower()
        if 'yes' in response:
            self.ask_specific_medicine_needs()
    
    def ask_specific_medicine_needs(self):
        """Ask specific medicine needs"""
        self.print_slow("\nBot: Are you currently searching for a medicine for a specific condition?")
        print("  (e.g., cold, migraine, vitamin deficiency, fever, pain)")
        self.user_profile['condition'] = self.get_user_input()
        
        self.print_slow("\nBot: Would you like to compare brand vs. generic options? (Yes/No)")
        self.user_profile['compare_brands'] = self.get_user_input().lower()
        
        self.print_slow("\nBot: Are you open to herbal or alternative recommendations? (Yes/No)")
        self.user_profile['alternative_medicine'] = self.get_user_input().lower()
        
        self.print_slow("\nBot: Would you like price transparency for your chosen drug? (Yes/No)")
        self.user_profile['price_transparency'] = self.get_user_input().lower()
    
    # ===== Summary and Confirmation =====
    def display_summary(self):
        """Display user profile summary"""
        self.print_slow("\n\n📋 Here's a summary of what I learned about you 👇")
        print("=" * 70)
        
        for key, value in self.user_profile.items():
            formatted_key = key.replace('_', ' ').title()
            print(f"  {formatted_key}: {value}")
        
        print("=" * 70)
        
        self.print_slow("\nBot: Would you like to review or edit any detail before I show your recommendations? (Yes/No)")
        response = self.get_user_input().lower()
        if 'yes' in response:
            self.print_slow("\nBot: Which field would you like to edit? (Enter the field name or 'done' to continue)")
            # Simple edit functionality
            return False
        return True
    
    # ===== Recommendation Functions =====
    def fetch_product_details(self, ean: str) -> Dict:
        """Fetch product details from OpenBeautyFacts API"""
        url = f"https://world.openbeautyfacts.org/api/v2/product/{ean}.json"
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 1:
                    return data.get('product', {})
        except Exception as e:
            pass
        return {}
    
    def recommend_medicine(self):
        """Recommend medicine based on user profile"""
        condition = self.user_profile.get('condition', '').lower()
        
        # Simple keyword matching for medicine recommendation
        recommendations = []
        
        if any(word in condition for word in ['fever', 'pain', 'headache', 'body ache']):
            recommendations.append('paracetamol')
            recommendations.append('dolo_650')
            recommendations.append('ibuprofen')
        
        if any(word in condition for word in ['cold', 'allergy', 'sneeze']):
            recommendations.append('cetirizine')
        
        if any(word in condition for word in ['acidity', 'stomach', 'acid', 'gerd']):
            recommendations.append('pantoprazole')
        
        if not recommendations:
            # Default recommendations
            recommendations = ['paracetamol', 'cetirizine', 'pantoprazole']
        
        self.print_slow("\n\n✨ Based on your health profile, here are my medicine recommendations:\n")
        time.sleep(0.5)
        
        for idx, med_key in enumerate(recommendations[:3], 1):
            med = self.medicine_db.get(med_key)
            if not med:
                continue
                
            print(f"\n{'='*70}")
            self.print_slow(f"💊 Recommendation #{idx}: {med['name']}")
            print(f"{'='*70}")
            
            self.print_slow(f"\n📋 Purpose: {med['purpose']}")
            print(f"🧪 Ingredients: {med['ingredients']}")
            print(f"💰 Budget: Typically available in {self.user_profile.get('medicine_budget', 'affordable')} range")
            print(f"🏷️  Brands: {', '.join(med['brands'])}")
            
            # Safety information based on user profile
            self.print_slow("\n🛡️ Safety Information:")
            
            # Check age
            print(f"  ✓ Age Suitability: {med['age']}")
            
            # Check pregnancy
            if self.user_profile.get('gender', '').lower() in ['female', 'woman']:
                print(f"  ✓ Pregnancy: {med['pregnancy']}")
            
            # Check diabetes
            if 'diabetes' in self.user_profile.get('chronic_illnesses', '').lower():
                print(f"  ✓ Diabetes: {med['diabetes']}")
                
            # Side effects
            print(f"  ⚠️  Side Effects: {med['sideEffects']}")
            print(f"  ⚠️  Warnings: {med['warnings']}")
            
            # Drug interactions
            if self.user_profile.get('current_medications', 'None') != 'None':
                self.print_slow(f"\n⚠️ IMPORTANT - Drug Interactions:")
                print(f"  This medicine may interact with: {med['interactions']}")
                print(f"  Your current medications: {self.user_profile['current_medications']}")
                self.print_slow("  Please consult your doctor before taking this medicine!")
            
            # Alternatives
            if self.user_profile.get('generic_preference') == 'yes' or self.user_profile.get('compare_brands') == 'yes':
                self.print_slow(f"\n💡 Alternatives:")
                print(f"  {', '.join(med['alternatives'])}")
            
            # Trust factors
            self.print_slow(f"\n✅ Trust Factors:")
            for trust in med['trust']:
                print(f"  • {trust}")
            
            # Rationale
            self.print_slow("\n💡 Why I recommend this:")
            self.generate_medicine_rationale(med, idx, condition)
            
            print(f"{'='*70}")
            time.sleep(0.3)
    
    def generate_medicine_rationale(self, med: Dict, rank: int, condition: str):
        """Generate rationale for medicine recommendation"""
        reasons = []
        
        if rank == 1:
            reasons.append("⭐ Best match for your reported condition")
        
        # Check safety based on profile
        if 'safe' in med.get('diabetes', '').lower() and 'diabetes' in self.user_profile.get('chronic_illnesses', '').lower():
            reasons.append("Safe for diabetic patients")
        
        if 'safe' in med.get('pregnancy', '').lower():
            reasons.append("Generally safe medication")
        
        # Trust factors
        if 'WHO' in ' '.join(med.get('trust', [])):
            reasons.append("WHO-approved medication")
        
        # Budget friendly
        budget = self.user_profile.get('medicine_budget', '')
        if '0-200' in budget or '200-500' in budget:
            reasons.append("Affordable and cost-effective")
        
        # Generic preference
        if self.user_profile.get('generic_preference') == 'yes':
            reasons.append("Available in generic formulations")
        
        # Display reasons
        if reasons:
            for reason in reasons:
                print(f"  ✓ {reason}")
        else:
            print(f"  ✓ Commonly prescribed for your condition")
            print(f"  ✓ Well-tolerated by most patients")
    
    def categorize_product(self, product_name: str) -> str:
        """Determine product category from name"""
        name_lower = product_name.lower()
        
        # Skincare
        if any(word in name_lower for word in ['cleanser', 'cleansing', 'wash', 'foam']):
            return 'cleanser'
        elif any(word in name_lower for word in ['moisturizer', 'moisturiser', 'cream', 'hydrating']):
            return 'moisturizer'
        elif any(word in name_lower for word in ['serum', 'essence']):
            return 'serum'
        elif any(word in name_lower for word in ['sunscreen', 'spf']):
            return 'sunscreen'
        
        # Haircare
        elif any(word in name_lower for word in ['shampoo']):
            return 'shampoo'
        elif any(word in name_lower for word in ['conditioner']):
            return 'conditioner'
        
        # Food
        elif any(word in name_lower for word in ['chocolate', 'snack', 'biscuit', 'chips']):
            return 'snack'
        elif any(word in name_lower for word in ['drink', 'juice', 'water']):
            return 'beverage'
        
        return 'other'
    
    def filter_products(self, category: str) -> List[Tuple[str, str]]:
        """Filter products based on user preferences"""
        filtered_products = []
        
        if category == 'cosmetics':
            specific_product = self.user_profile.get('specific_product', '').lower()
        elif category == 'food':
            specific_product = self.user_profile.get('specific_food', '').lower()
        else:
            return []
        
        for idx, row in self.df.iterrows():
            product_name = str(row.iloc[0])
            ean = str(row.iloc[1])
            
            prod_category = self.categorize_product(product_name)
            
            if specific_product in product_name.lower():
                filtered_products.append((product_name, ean))
        
        return filtered_products[:5]
    
    def recommend_products(self, category: str):
        """Recommend products based on category"""
        filtered_products = self.filter_products(category)
        
        if not filtered_products:
            self.print_slow("\nBot: Let me show you some popular products from our database...")
            filtered_products = [(str(row.iloc[0]), str(row.iloc[1])) for idx, row in self.df.head(3).iterrows()]
        
        self.print_slow(f"\n✨ Based on your preferences, here are my top recommendations:\n")
        time.sleep(0.5)
        
        for idx, (product_name, ean) in enumerate(filtered_products, 1):
            print(f"\n{'='*70}")
            self.print_slow(f"🎯 Recommendation #{idx}: {product_name}")
            print(f"📦 EAN: {ean}")
            
            # Fetch API details
            self.print_slow("\n⏳ Fetching product details from database...")
            details = self.fetch_product_details(ean)
            
            if details:
                self.display_product_details(details)
                self.print_slow("\n💡 Why I recommend this product:")
                self.generate_product_rationale(details, idx)
            
            print(f"{'='*70}")
            time.sleep(0.3)
    
    def display_product_details(self, details: Dict):
        """Display product details from API"""
        self.print_slow("\n📋 Product Details:")
        
        if 'brands' in details and details['brands']:
            print(f"  🏷️  Brand: {details['brands']}")
        
        if 'product_name' in details:
            print(f"  📝 Name: {details['product_name']}")
        
        # Price
        if 'price' in details and details['price']:
            print(f"  💰 MRP: {details['price']}")
        
        # Quantity
        if 'quantity' in details:
            print(f"  📏 Quantity: {details['quantity']}")
        
        # Ratings
        if 'nutriscore_grade' in details:
            print(f"  ⭐ Nutri-Score: {details['nutriscore_grade'].upper()}")
        
        if 'ecoscore_grade' in details:
            print(f"  🌱 Eco-Score: {details['ecoscore_grade'].upper()}")
        
        # Ingredients
        if 'ingredients_text' in details:
            ingredients = details['ingredients_text'][:150]
            print(f"  🧪 Key Ingredients: {ingredients}...")
        
        # Allergens check
        user_allergens = self.user_profile.get('allergens', '').lower()
        if 'allergens' in details and details['allergens'] and user_allergens:
            self.print_slow(f"\n  ⚠️ ALLERGEN ALERT:")
            print(f"     Product contains: {details['allergens']}")
            print(f"     Your allergens: {user_allergens}")
    
    def generate_product_rationale(self, details: Dict, rank: int):
        """Generate rationale for product recommendation"""
        reasons = []
        
        if rank == 1:
            reasons.append("⭐ Top match for your specific requirements")
        
        # Dietary preferences
        diet_pref = self.user_profile.get('dietary_preferences', '').lower()
        if 'vegan' in diet_pref and details.get('vegan') == 1:
            reasons.append("Matches your vegan preference")
        
        # Organic preference
        if self.user_profile.get('organic_preference') == 'yes' and 'organic' in details.get('labels', '').lower():
            reasons.append("Organic certified product")
        
        # Quality ratings
        if details.get('nutriscore_grade') in ['a', 'A']:
            reasons.append("Excellent nutritional quality (Grade A)")
        
        if details.get('ecoscore_grade') in ['a', 'A']:
            reasons.append("Outstanding environmental impact")
        
        # Ingredients safety
        if self.user_profile.get('transparency_reports') == 'yes':
            reasons.append("Full ingredient transparency available")
        
        if reasons:
            for reason in reasons:
                print(f"  ✓ {reason}")
        else:
            print(f"  ✓ Popular choice in this category")
            print(f"  ✓ Good quality-to-price ratio")
    
    def run(self):
        """Main conversation flow"""
        # Welcome
        self.welcome_message()
        
        # Step 1: Basic Profile
        self.collect_basic_profile()
        
        # Step 2: Category Selection
        category = self.select_category()
        self.user_profile['category'] = category
        
        # Step 3: Category-specific questions
        if category == 'cosmetics':
            self.collect_cosmetics_preferences()
        elif category == 'food':
            self.collect_food_preferences()
        elif category == 'medicine':
            self.collect_medicine_preferences()
        
        # Step 4: Summary
        confirmed = self.display_summary()
        
        if not confirmed:
            self.print_slow("\nBot: Continuing with recommendations...")
        
        # Step 5: Generate Recommendations
        self.print_slow("\n\n🔍 Analyzing your profile and finding the best matches...")
        time.sleep(1.5)
        
        if category == 'medicine':
            self.recommend_medicine()
        else:
            self.recommend_products(category)
        
        # Closing
        self.print_slow("\n\n🌟 Thank you for using our recommendation system!")
        self.print_slow("I hope these recommendations help you find the perfect product for your needs! 💖")
        
        # Ask for another search
        self.print_slow("\nWould you like to search in another category? (yes/no)")
        response = self.get_user_input()
        if response.lower() in ['yes', 'y']:
            self.user_profile = {
                'name': self.user_profile['name'],
                'age': self.user_profile['age'],
                'allergens': self.user_profile['allergens']
            }
            self.run()


# Main execution
if __name__ == "__main__":
    excel_file = "beauty.xlsx"  # Replace with your actual file path
    
    try:
        advisor = ProductTransparencyAdvisor(excel_file)
        advisor.run()
    except FileNotFoundError:
        print(f"Error: Could not find file '{excel_file}'")
        print("Please ensure your Excel file is in the same directory.")
    except Exception as e:
        print(f"An error occurred: {e}")