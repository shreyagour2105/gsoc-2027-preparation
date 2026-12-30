// Package binding exercises a signed integer boundary without a Python runtime.
package binding

import (
	"errors"
	"math/big"
)

func Signed64(n *big.Int) (int64, error) {
	if n == nil || !n.IsInt64() {
		return 0, errors.New("not a signed 64-bit integer")
	}
	return n.Int64(), nil
}
