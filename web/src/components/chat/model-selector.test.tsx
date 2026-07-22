import { render, screen, fireEvent } from '@testing-library/react';
import ModelSelector from './model-selector';
import '@testing-library/jest-dom';

describe('ModelSelector', () => {
  it('renders all model options', () => {
    const mockOnChange = jest.fn();
    render(<ModelSelector value="auto" onChange={mockOnChange} />);
    
    expect(screen.getByText('Auto')).toBeInTheDocument();
    expect(screen.getByText('GPT-4o')).toBeInTheDocument();
  });

  it('calls onChange when selection changes', () => {
    const mockOnChange = jest.fn();
    render(<ModelSelector value="auto" onChange={mockOnChange} />);
    
    const select = screen.getByRole('combobox');
    fireEvent.change(select, { target: { value: 'gpt-4o' } });
    
    expect(mockOnChange).toHaveBeenCalledWith('gpt-4o');
  });
});
