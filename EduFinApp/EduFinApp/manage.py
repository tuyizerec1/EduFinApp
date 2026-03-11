from yourapp.models import Testing


Testing.objects.create(
    id=1,
    name="Financial Literacy",
    description="A course on budgeting basics"
)


Testing.objects.create(
    id=2,
    name="Investment 101",
    description="Introduction to stocks and bonds"
)