import { Link } from "react-router-dom";

export default function NotFoundPage() {
  return (
    <div className="grid min-h-screen place-items-center px-4">
      <div className="text-center">
        <p className="text-6xl font-bold text-brand-600">404</p>
        <p className="mt-2 text-lg text-slate-600">Page not found</p>
        <Link to="/" className="btn-primary mt-4">
          Go home
        </Link>
      </div>
    </div>
  );
}
