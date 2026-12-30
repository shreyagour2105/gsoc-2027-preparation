package binding

import (
	"math"
	"math/big"
	"testing"
)

func TestBoundary(t *testing.T) {
	for _, x := range []int64{math.MinInt64, 0, math.MaxInt64} {
		got, err := Signed64(big.NewInt(x))
		if err != nil || got != x {
			t.Fatal(x, got, err)
		}
	}
	if _, err := Signed64(nil); err == nil {
		t.Fatal("nil accepted")
	}
}

func FuzzInteger(f *testing.F) {
	for _, seed := range []string{"0", "-1", "9223372036854775808", "-9223372036854775809", "not a number"} {
		f.Add(seed)
	}
	f.Fuzz(func(t *testing.T, raw string) {
		if len(raw) > 256 {
			return
		}
		n, _ := new(big.Int).SetString(raw, 10)
		got, err := Signed64(n)
		if n == nil || n.Cmp(big.NewInt(math.MinInt64)) < 0 || n.Cmp(big.NewInt(math.MaxInt64)) > 0 {
			if err == nil {
				t.Fatal("out of bounds")
			}
		} else if err != nil || n.Cmp(big.NewInt(got)) != 0 {
			t.Fatal("not lossless")
		}
	})
}
