import argparse
def main():
    p=argparse.ArgumentParser(prog="omega-ref-reports",description="Non-canonical report validator. Does not execute REF experiments.")
    p.add_argument("--root",default=".")
    p.add_argument("--trusted-key",default=None)
    p.parse_args()
    print("BLOCKED: report validation is not implemented")
    return 2
if __name__=="__main__":
    raise SystemExit(main())
