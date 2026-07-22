import React from 'react'

type Props = React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: 'primary' | 'ghost' }

export default function Button({ variant = 'primary', className = '', ...props }: Props) {
  const base = 'px-4 py-2 rounded-md font-medium '
  const styles = variant === 'primary' ? 'bg-primary text-white' : 'bg-transparent border border-border text-white'
  return <button className={`${base} ${styles} ${className}`} {...props} />
}
