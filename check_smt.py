"""Use cvc5 directly on the archived SMT-LIB2 queries; this is not a model generator."""
from pathlib import Path
import cvc5
def main():
    print("cvc5:", cvc5.Solver().getVersion().decode())
    for name in ("K3", "K4", "selector-arithmetic", "parity28"):
        path = Path(__file__).parent / "models" / (name + ".smt2")
        solver = cvc5.Solver()
        solver.setOption("tlimit-per", "60000")
        parser = cvc5.InputParser(solver)
        parser.setFileInput(cvc5.InputLanguage.SMT_LIB_2_6, str(path))
        answers = []
        while True:
            command = parser.nextCommand()
            if command.isNull():
                break
            result = command.invoke(solver, parser.getSymbolManager())
            if command.getCommandName() == "check-sat":
                answers.append(result.strip())
        print(name + ":", ",".join(answers), flush=True)
        if answers != ["unsat"]:
            raise SystemExit("Unresolved or unexpected result: " + name)
if __name__ == "__main__":
    main()
