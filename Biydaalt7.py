
def fifo(pages, frames):
    memory = []
    faults = 0

    for page in pages:
        if page not in memory:
            faults += 1

            if len(memory) < frames:
                memory.append(page)
            else:
                memory.pop(0)
                memory.append(page)

        print("FIFO:", page, memory)

    return faults


def lru(pages, frames):
    memory = []
    faults = 0

    for page in pages:
        if page in memory:
            memory.remove(page)
            memory.append(page)
        else:
            faults += 1

            if len(memory) == frames:
                memory.pop(0)

            memory.append(page)

        print("LRU:", page, memory)

    return faults


def opt(pages, frames):
    memory = []
    faults = 0

    for i in range(len(pages)):
        page = pages[i]

        if page not in memory:
            faults += 1

            if len(memory) < frames:
                memory.append(page)
            else:
                future = pages[i + 1:]
                distances = []

                for old_page in memory:
                    if old_page in future:
                        distances.append(future.index(old_page))
                    else:
                        distances.append(float("inf"))

                remove_index = distances.index(max(distances))
                memory[remove_index] = page

        print("OPT:", page, memory)

    return faults


print("OS Simulator - Page Replacement")

pages = input("Enter page sequence (example: 1 2 3 4 1): ")
pages = [int(x) for x in pages.split()]

frames = int(input("Enter number of frames: "))

if frames <= 0:
    print("Frames must be greater than zero.")
else:
    print("\n===== RESULTS =====")

    fifo_result = fifo(pages, frames)
    lru_result = lru(pages, frames)
    opt_result = opt(pages, frames)

    print("\n===== PAGE FAULT COMPARISON =====")
    print("FIFO:", fifo_result)
    print("LRU:", lru_result)
    print("OPT:", opt_result)
