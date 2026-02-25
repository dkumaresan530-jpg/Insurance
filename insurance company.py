import uuid

class InsurancePolicy:
    def __init__(self, customer_name, age, policy_type, policy_term_years, base_premium):
        self.policy_number = self.generate_unique_policy_number()
        self.customer_name = customer_name
        self.age = age
        self.policy_type = policy_type
        self.policy_term_years = policy_term_years
        self.base_premium = base_premium
        self.premium_amount = self.calculate_premium()
        self.max_claim_amount = self.calculate_max_claim()

    def generate_unique_policy_number(self):
        # Generate a unique 16-digit number for policy
        return str(uuid.uuid4().int)[:16]

    def calculate_premium(self):
        age_factor = 1 + (self.age - 25) * 0.02 if self.age > 25 else 1
        term_factor = 1 + (self.policy_term_years / 10) * 0.05
        premium = self.base_premium * age_factor * term_factor
        return round(premium, 2)

    def calculate_max_claim(self):
        # Max claim based on type and base premium
        base_multiplier = {
            'life': 20,
            'health': 10,
            'auto': 8,
            'other': 5
        }
        multiplier = base_multiplier.get(self.policy_type.lower(), 5)

        if self.base_premium > 50000:
            multiplier += 5
        elif self.base_premium > 20000:
            multiplier += 3
        elif self.base_premium > 10000:
            multiplier += 1

        return round(self.base_premium * multiplier, 2)

    def get_interest_rate(self):
        rates = {
            'life': 0.05,          # 5%
            'health': 0.0,         # Pure protection, no interest
            'endowment': 0.06,     # 6%
            'ulip': 0.08,          # 8%
            'auto': 0.0,           # No interest, pure coverage
            'other': 0.03          # Default 3%
        }
        return rates.get(self.policy_type.lower(), 0.03)

    def calculate_interest_earned(self):
        rate = self.get_interest_rate()
        interest = self.base_premium * rate * self.policy_term_years
        return round(interest, 2)

    def display_policy(self):
        print("\nPolicy Details:")
        print(f"Policy Number: {self.policy_number}")
        print(f"Customer Name: {self.customer_name}")
        print(f"Age: {self.age}")
        print(f"Policy Type: {self.policy_type}")
        print(f"Policy Term (Years): {self.policy_term_years}")
        print(f"Premium Amount (per year): ₹{self.premium_amount}")
        print(f"Maximum Claim Amount: ₹{self.max_claim_amount}")
        print(f"Estimated Interest Earned Over Term: ₹{self.calculate_interest_earned()}")


class InsuranceCompany:
    def __init__(self):
        self.policies = []

    def add_policy(self):
        print("\nEnter new policy details:")
        customer_name = input("Customer Name: ")
        
        while True:
            try:
                age = int(input("Age (years): "))
                if age < 18 or age > 80:
                    print("Age should be between 18 and 80.")
                    continue
                break
            except ValueError:
                print("Please enter a valid number for age.")

        policy_type = input("Policy Type (Life/Health/Auto/Other/Endowment/ULIP): ")

        while True:
            try:
                policy_term_years = int(input("Policy Term (years): "))
                if policy_term_years <= 0 or policy_term_years > 30:
                    print("Policy term should be between 1 and 30 years.")
                    continue
                break
            except ValueError:
                print("Please enter a valid number for policy term.")

        while True:
            try:
                base_premium = float(input("Base Premium Amount (₹): "))
                if base_premium <= 0:
                    print("Premium must be positive.")
                    continue
                break
            except ValueError:
                print("Please enter a valid number for premium.")

        policy = InsurancePolicy(customer_name, age, policy_type, policy_term_years, base_premium)
        self.policies.append(policy)
        print("Policy added successfully!")
        policy.display_policy()

    def view_policies(self):
        if not self.policies:
            print("No policies available.")
            return
        print("\nAll Insurance Policies:")
        for policy in self.policies:
            policy.display_policy()

    def calculate_total_premiums(self):
        total = sum(policy.premium_amount for policy in self.policies)
        print(f"\nTotal Annual Premiums from all policies: ₹{total}")


def display_menu():
    print("\nInsurance Company System - India Based")
    print("1. Add New Policy")
    print("2. View All Policies")
    print("3. Calculate Total Annual Premiums")
    print("4. Exit")


def main():
    company = InsuranceCompany()
    while True:
        display_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            company.add_policy()
        elif choice == "2":
            company.view_policies()
        elif choice == "3":
            company.calculate_total_premiums()
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()




##Introduction
##Explain the purpose: to develop a simple insurance policy management system simulating real-world Indian insurance features.
##
##Mention using Python with object-oriented programming for clarity and scalability.
##
##Unique Policy Number Generation
##Policies get unique 16-digit numbers automatically, similar to bank accounts, using UUID.
##
##Ensures no duplicate policy numbers, critical for tracking.
##
##Premium Calculation
##Premium depends on customer’s age and policy term.
##
##Introduced factors to increase premium for older age and longer policy terms.
##
##Reflects realistic insurance pricing logic.
##
##Dynamic Maximum Claim Amount
##Maximum claim changes based on policy type (life, health, auto, etc.) and base premium.
##
##Higher premiums lead to higher claim amounts, mirroring actual insurance policies.
##
##Interest Rate & Interest Earned
##Added estimated interest/returns for policies like life and endowment plans based on typical Indian insurance rates.
##
##Interest is zero for pure protection policies like health or auto.
##
##Helps users understand potential benefits beyond just protection.
##
##Input Validations
##User inputs (age, term, premium) are validated for logical ranges to avoid errors.
##
##Improves program robustness and usability.
##
##Program Flow
##Interactive menu-driven program allowing users to add policies, view all policies, or calculate total premiums.
##
##Easy-to-understand user interface for the console environment.
##
##Benefits & Extensions
##Demonstrates fundamental insurance concepts and Python programming skills.
##
##Can be extended with persistent storage, claims management, or GUI for wider use.
##
##Useful as a teaching tool and step toward real-world insurance software.
##
##Summary
##Combines unique ID generation, premium & claim calculations, and interest estimates.
##
##Models important Indian insurance industry practices realistically.





















