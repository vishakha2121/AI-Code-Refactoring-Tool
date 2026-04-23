import { render, screen } from '@testing-library/react';
import App from '../../frontend/src/App';

test('renders app without crashing', () => {
  render(<App />);
  expect(screen.getByText(/AI Code Refactoring Tool/i)).toBeInTheDocument();
});