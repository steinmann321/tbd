/**
 * Example test file demonstrating TDD setup.
 * Run with: npm test
 */
import { describe, it, expect } from 'vitest'

describe('Basic Tests', () => {
  it('performs basic assertion', () => {
    expect(1 + 1).toBe(2)
  })

  it('tests string operations', () => {
    const result = 'hello'.toUpperCase()
    expect(result).toBe('HELLO')
  })

  it('tests array operations', () => {
    const arr = [1, 2, 3]
    expect(arr).toHaveLength(3)
    expect(arr).toContain(2)
  })
})

describe('Math Operations', () => {
  it('adds numbers correctly', () => {
    expect(2 + 2).toBe(4)
  })

  it('subtracts numbers correctly', () => {
    expect(5 - 3).toBe(2)
  })
})
