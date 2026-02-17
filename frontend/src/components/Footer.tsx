import { Sprout, Mail, Phone, ExternalLink } from "lucide-react";

const Footer = () => {
  return (
    <footer className="w-full bg-card border-t border-border mt-8">
      <div className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {/* Brand */}
          <div className="space-y-3">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 rounded-full flex items-center justify-center">
                {/* <Sprout className="w-4 h-4 text-primary-foreground" /> */}
                <img
                  src="https://lims.kaopdata.co.ke/img/kalro.png"
                  alt="KALRO Logo"
                  width={40}
                  height={40}
                  className="absolute"
                />
              </div>
              <span className="font-bold text-foreground">
                Kenya Fertilizer Recommender
              </span>
            </div>
            <p className="text-sm text-muted-foreground leading-relaxed">
              AI-powered fertilizer recommendations by KALRO, empowering Kenyan farmers
              with data-driven agricultural decisions.
            </p>
          </div>

          {/* Quick Links */}
          <div className="space-y-3">
            <h4 className="font-semibold text-foreground text-sm">Resources</h4>
            <ul className="space-y-2">
              <li>
                <a
                  href="https://www.kalro.org"
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-sm text-muted-foreground hover:text-green-700 flex items-center gap-1.5 transition-colors"
                >
                  <ExternalLink className="w-3.5 h-3.5" />
                  KALRO Official Website
                </a>
              </li>
              <li>
                <a
                  href="https://keep.kalro.org"
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-sm text-muted-foreground hover:text-green-700 flex items-center gap-1.5 transition-colors"
                >
                  <ExternalLink className="w-3.5 h-3.5" />
                  KALRO Digital Platform
                </a>
              </li>
            </ul>
          </div>

          {/* Contact */}
          <div className="space-y-3">
            <h4 className="font-semibold text-foreground text-sm">Contact</h4>
            <ul className="space-y-2">
              <li className="flex items-center gap-1.5 text-sm text-muted-foreground">
                <Mail className="w-3.5 h-3.5" />
                info@kalro.org
              </li>
              <li className="flex items-center gap-1.5 text-sm text-muted-foreground">
                <Phone className="w-3.5 h-3.5" />
                +254 722 206 986
              </li>
            </ul>
          </div>
        </div>

        <div className="mt-8 pt-4 border-t border-border flex flex-col sm:flex-row items-center justify-between gap-2">
          <p className="text-xs text-muted-foreground">
            © {new Date().getFullYear()} KALRO – Kenya Agricultural &amp; Livestock
            Research Organization. All rights reserved.
          </p>
          <p className="text-xs text-muted-foreground">
            Fertilizer Recommendation System v1.0
          </p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
