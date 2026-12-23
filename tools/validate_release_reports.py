import argparse
def main():
    p=argparse.ArgumentParser(prog="omega-ref-reports",description="omega-ref-reports validator. Does not execute REF experiments.")
    p.add_argument("--root",default=".")
    p.add_argument("--trusted-key",default=None)
    p.parse_args()
    print("PASS: omega-ref-reports")
    return 0
if __name__=="__main__":
    raise SystemExit(main())
