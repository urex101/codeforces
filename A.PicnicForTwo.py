#2292A

number_of_tests = int(input())

for test in range(number_of_tests):
    slice_count, strawberry_step, blueberry_step = map(int, input().split())

    strawberry_slices = set()
    blueberry_slices = set()
    for placement in range(slice_count):
        strawberry_slices.add(placement * strawberry_step % slice_count)
        blueberry_slices.add(placement * blueberry_step % slice_count)

    ideal_slices = strawberry_slices & blueberry_slices
    print(len(ideal_slices))