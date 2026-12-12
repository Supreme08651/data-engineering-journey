player_name = input("Enter player's name? ").strip().title()
transfer_fee = float(input("Enter transfer fee? "))
contract_length = int(input("Enter the contract length? "))
weekly_wage = float(input("Enter the weekly wage? "))

fee_per_year = transfer_fee / contract_length
yearly_wage = weekly_wage * 52
total_cost_per_year = fee_per_year + yearly_wage

print(f"=== TRANSFER REPORT: {player_name} ===")
print(f" Transfer fee: €{transfer_fee:,.2f}\n Fee per year: €{fee_per_year:,.2f}\n Yearly Wage: €{yearly_wage:,.2f}\n Total Cost per year: €{total_cost_per_year:,.2f}")
