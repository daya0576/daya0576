from client import get_quote

SIGNATURE = (
    "\n\n---\n\n"
    "Henry Zhu (@daya0576) · SRE · Creator of [Beaver Habit Tracker](https://beaverhabits.com) · "
    "[Blog](https://changchen.me) · [LinkedIn](https://www.linkedin.com/in/daya0576/) · [X](https://x.com/daya0576)\n"
)


def generate_readme():
    s = get_quote()
    print("quote of the day: " + s)
    with open("../readme.md", "w+") as f:
        f.write(s.rstrip() + SIGNATURE)


if __name__ == "__main__":
    generate_readme()
