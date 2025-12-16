import hashlib
import random
import string
import time
import json
import csv


class Pipeline:
    def __init__(self, start, components, end):
        self.start_component = start
        self.components = components
        self.end = end

        if self.components:
            self.components[0].input = self.start_component.output()
            for c, c_next in zip(self.components, self.components[1:]):
                c_next.input = c.output()
            self.end.input = self.components[-1].output()
        else:
            self.end.input = self.start_component.output()

    def run(self):
        self.end.run()


class Generator:
    def __init__(self, n, errors_distribution):
        self.n = n
        self.errors_distribution = errors_distribution

    def random_name(self):
        first = "".join(
            random.choices(string.ascii_letters, k=random.randint(3, 7))
        ).capitalize()
        last = "".join(
            random.choices(string.ascii_letters, k=random.randint(4, 8))
        ).capitalize()
        return f"{first} {last}"

    def random_email(self, name):
        username = name.lower().replace(" ", ".")
        domains = ["example.com", "mail.net", "data.org", "test.io"]
        return f"{username}@{random.choice(domains)}"

    def compute_hash(self, data):
        data_str = json.dumps(
            {k: v for k, v in data.items() if k != "hash"}, sort_keys=True
        )
        return hashlib.sha256(data_str.encode("utf-8")).hexdigest()

    def output(self):
        for i in range(self.n):
            name = self.random_name()
            email = self.random_email(name)
            age = random.randint(10, 90)

            row = {"id": i, "name": name, "email": email, "age": age}

            error_type = random.choices(
                population=[
                    "ok",
                    "bad_hash",
                    "missing_field",
                    "wrong_type",
                    "negative_age",
                    "invalid_email",
                ],
                weights=self.errors_distribution,
                k=1,
            )[0]

            if error_type == "missing_field":
                field_to_remove = random.choice(["id", "name", "email", "age"])
                del row[field_to_remove]
            elif error_type == "wrong_type":
                row["age"] = str(row["age"])
            elif error_type == "negative_age":
                row["age"] = -abs(row["age"])
            elif error_type == "invalid_email":
                row["email"] = "invalid_email_format"

            if error_type == "bad_hash":
                row["hash"] = hashlib.sha256(str(i).encode()).hexdigest()
            else:
                row["hash"] = self.compute_hash(row)

            yield row


class CheckHash:
    def compute_hash(self, data):
        data_str = json.dumps(
            {k: v for k, v in data.items() if k != "hash"}, sort_keys=True
        )
        return hashlib.sha256(data_str.encode("utf-8")).hexdigest()

    def output(self):
        for row in self.input:
            recalculated = self.compute_hash(row)
            if row.get("hash") == recalculated:
                yield row


class CheckData:
    def output(self):
        for row in self.input:
            if "name" not in row or not isinstance(row["name"], str):
                continue
            if "email" not in row or "@" not in row["email"]:
                continue
            if "age" not in row or not isinstance(row["age"], int) or row["age"] <= 0:
                continue
            yield row


class SaveToCSV:
    def __init__(self, filename):
        self.filename = filename

    def run(self):
        with open(self.filename, "w", newline="") as f:
            fieldnames = ["id", "name", "email", "age", "hash"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            valid_count = 0
            for row in self.input:
                writer.writerow(row)
                valid_count += 1


def main():
    n = 100_000
    filename = "data.csv"
    errors_distribution = [95, 1, 1, 1, 1, 1]

    generator = Generator(n, errors_distribution)
    save_to_csv = SaveToCSV(filename)
    base_pipeline = Pipeline(generator, [], save_to_csv)

    start = time.perf_counter()
    base_pipeline.run()
    end = time.perf_counter()
    base_duration = end - start

    check_hash = CheckHash()
    check_data = CheckData()
    components = [check_hash, check_data]
    full_pipeline = Pipeline(generator, components, save_to_csv)

    start = time.perf_counter()
    full_pipeline.run()
    end = time.perf_counter()
    full_duration = end - start

    print(f"Baseline pipeline: {base_duration:.3f}s")
    print(f"Validation pipeline: {full_duration:.3f}s")


if __name__ == "__main__":
    main()
