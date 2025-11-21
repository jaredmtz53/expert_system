from kb_loader import load_rules
from engine import ForwardChainingEngine

KB_PATH = "kb/laptop_rules.json"

def collect_initial_facts():
    facts = []
    # TODO: Ask more questions to collect facts for reasoning
    if input("Is portability important? (y/n): ").lower().startswith("y"):
        facts.append("portable")
    if input("Do you need long battery life? (y/n): ").lower().startswith("y"):
        facts.append("long_battery")
    if input("Is your budget high? (y/n): ").lower().startswith("y"):
        facts.append("budget_high")
    if input("Do you need a laptop for gaming? (y/n): ").lower().startswith("y"):
        facts.append("needs_gaming")

    if input("Will you use demanding creative apps (video editing/3D/CAD)? (y/n): ").lower().startswith("y"):
        facts.append("needs_workstation")

    if input("Do you prefer a 2-in-1 touchscreen laptop? (y/n): ").lower().startswith("y"):
        facts.append("wants_2in1")

    if input("Are you mostly doing basic schoolwork/documents? (y/n): ").lower().startswith("y"):
        facts.append("basic_use")

    if input("Is your budget low? (y/n): ").lower().startswith("y"):
        facts.append("budget_low")
    return facts

def main():
    # TODO: Load rules, create engine, assert facts, and run inference
    rules = load_rules(KB_PATH)
    engine = ForwardChainingEngine(rules)
    initial_facts = collect_initial_facts()
    engine.assert_facts(initial_facts)
    engine.run()
    result = engine.conclusions()
    if result["recommendations"]:
        print("\n=> Recommendations: ")
        for r in result["recommendations"]:
            print("   -", r)
    else:
        print("\n=> No Recommendations: ")

    print("\n=> Explanation (rules fired):")
    for step in result["trace"]:
        print(f" - {step['rule']} added {step['added']}")


if __name__ == "__main__":
    main()
