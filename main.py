from BitFlags import BitFlags

def main():
    bf = BitFlags(10)

    bf.add(3)
    bf.add(7)

    print("contains(3):", bf.contains(3))
    print("contains(4):", bf.contains(4))

    bf.remove(3)
    print("after remove(3):", bf.contains(3))

    print("count:", bf.count())

    bf.clear()
    print("after clear count:", bf.count())

    a = BitFlags(10)
    b = BitFlags(10)

    a.add(1)
    a.add(2)

    b.add(2)
    b.add(3)

    u = a.union(b)
    i = a.intersection(b)

    print("union contains 1:", u.contains(1))
    print("union contains 3:", u.contains(3))
    print("intersection contains 2:", i.contains(2))


    print("\nTests")

    def test_add():
        bf = BitFlags(10)
        bf.add(3)
        assert bf.contains(3) == True
        print("test_add passed")

    def test_remove():
        bf = BitFlags(10)
        bf.add(5)
        bf.remove(5)
        assert bf.contains(5) == False
        print("test_remove passed")

    def test_contains():
        bf = BitFlags(10)
        bf.add(2)
        assert bf.contains(2) == True
        assert bf.contains(3) == False
        print("test_contains passed")

    def test_count():
        bf = BitFlags(10)
        bf.add(1)
        bf.add(3)
        bf.add(7)
        assert bf.count() == 3
        print("test_count passed")

    def test_clear():
        bf = BitFlags(10)
        bf.add(1)
        bf.add(2)
        bf.clear()
        assert bf.count() == 0
        print("test_clear passed")

    def test_union():
        a = BitFlags(10)
        b = BitFlags(10)

        a.add(1)
        a.add(3)

        b.add(3)
        b.add(5)

        c = a.union(b)

        assert c.contains(1)
        assert c.contains(3)
        assert c.contains(5)
        print("test_union passed")

    def test_intersection():
        a = BitFlags(10)
        b = BitFlags(10)

        a.add(2)
        a.add(4)

        b.add(4)
        b.add(6)

        c = a.intersection(b)

        assert c.contains(4)
        assert not c.contains(2)
        print("test_intersection passed")

    test_add()
    test_remove()
    test_contains()
    test_count()
    test_clear()
    test_union()
    test_intersection()


if __name__ == "__main__":
    main()