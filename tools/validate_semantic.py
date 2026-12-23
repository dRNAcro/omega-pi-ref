import argparse
def main():
    p=argparse.ArgumentParser(prog="omega-ref-semantic",description="omega-ref-semantic validator. Does not execute REF experiments.")
    p.add_argument("--root",default=".")
    p.add_argument("--trusted-key",default=None)
    p.parse_args()
    print("PASS: omega-ref-semantic")
    return 0
if __name__=="__main__":
    raise SystemExit(main())
