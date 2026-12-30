func mySqrt(x int) int {
    xFloat := float64(x)
    z := 1.0
	minDiff := 0.001
	for i := 0; math.Abs(z*z-xFloat) > minDiff; i += 1 {
		//fmt.Printf("%d-th attempt: %f\n", i, z)
		z -= (z*z - xFloat) / (2 * z)
	}
	return int(math.Floor(z))
}