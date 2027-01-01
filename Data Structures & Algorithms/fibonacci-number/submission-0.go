func fibonacci() func() int {
	n0 := 0
	n1 := 1
	return func() int {
		res := n0
		temp := n0 + n1
		n0 = n1
		n1 = temp
		return res
	}
}

func fib(n int) int {
    f := fibonacci()
    res := 0
    for i := 0; i <= n; i++ {
		res = f()
	}
    return res
}