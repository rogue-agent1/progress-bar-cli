import sys, time, argparse

def bar(current, total, width=40, char="█", empty="░", prefix="", suffix=""):
    pct = current / total if total else 0
    filled = int(width * pct)
    b = char * filled + empty * (width - filled)
    return f"\r{prefix} |{b}| {pct*100:.1f}% {suffix}"

def main():
    p = argparse.ArgumentParser(description="Progress bar")
    p.add_argument("current", type=float, nargs="?")
    p.add_argument("total", type=float, nargs="?")
    p.add_argument("-w", "--width", type=int, default=40)
    p.add_argument("--demo", action="store_true")
    args = p.parse_args()
    if args.demo:
        for i in range(101):
            sys.stdout.write(bar(i, 100, args.width, suffix=f"{i}/100"))
            sys.stdout.flush()
            time.sleep(0.03)
        print()
    elif args.current is not None and args.total is not None:
        print(bar(args.current, args.total, args.width))
    else:
        p.print_help()

if __name__ == "__main__":
    main()
