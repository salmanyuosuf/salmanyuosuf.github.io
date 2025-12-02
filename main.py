import React, { useState, useEffect } from 'react';
import { 
  ShoppingCart, 
  Search, 
  Menu, 
  X, 
  Phone, 
  MapPin, 
  Facebook, 
  Instagram, 
  Heart, 
  Star, 
  CheckCircle, 
  Truck, 
  MessageCircle,
  ShieldCheck,
  ChevronRight,
  Filter
} from 'lucide-react';

// --- MOCK DATA ---
const CATEGORIES = [
  { id: 'parrots', name: 'Parrots & Birds', image: 'https://images.unsplash.com/photo-1552728089-57bdde30beb8?auto=format&fit=crop&q=80&w=400', count: '12 Available' },
  { id: 'cats', name: 'Cats & Kittens', image: 'https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&q=80&w=400', count: '8 Available' },
  { id: 'chickens', name: 'Exotic Chickens', image: 'https://images.unsplash.com/photo-1548550023-2bdb3c5beed7?auto=format&fit=crop&q=80&w=400', count: '15 Available' },
  { id: 'food', name: 'Premium Feed', image: 'https://images.unsplash.com/photo-1589924691195-414187419629?auto=format&fit=crop&q=80&w=400', count: '50+ Items' },
  { id: 'meds', name: 'Medicines', image: 'https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&q=80&w=400', count: 'Vet Approved' },
  { id: 'cages', name: 'Cages & Toys', image: 'https://images.unsplash.com/photo-1555685812-4b943f1cb0eb?auto=format&fit=crop&q=80&w=400', count: 'Heavy Duty' },
];

const PRODUCTS = [
  { id: 1, name: 'Blue Ringneck Parrot', category: 'parrots', price: 450, type: 'animal', image: 'https://images.unsplash.com/photo-1549497034-77a83d47d636?auto=format&fit=crop&q=80&w=600', rating: 5, status: '1 Left', age: '6 Months', gender: 'Male' },
  { id: 2, name: 'Persian White Kitten', category: 'cats', price: 800, type: 'animal', image: 'https://images.unsplash.com/photo-1513245543132-31f507417b26?auto=format&fit=crop&q=80&w=600', rating: 5, status: 'New Arrival', age: '3 Months', gender: 'Female' },
  { id: 3, name: 'Silkie Chicken Pair', category: 'chickens', price: 120, type: 'animal', image: 'https://images.unsplash.com/photo-1579222473432-841f3e7fc778?auto=format&fit=crop&q=80&w=600', rating: 4, status: 'In Stock', age: '1 Year', gender: 'Pair' },
  { id: 4, name: 'Large Steel Bird Cage', category: 'cages', price: 150, type: 'accessory', image: 'https://images.unsplash.com/photo-1596238779603-5b8d4c935616?auto=format&fit=crop&q=80&w=600', rating: 4.5, status: 'Best Seller', specs: '5ft x 3ft' },
  { id: 5, name: 'Royal Canin Cat Food', category: 'food', price: 45, type: 'accessory', image: 'https://images.unsplash.com/photo-1568640347023-a616a30bc3bd?auto=format&fit=crop&q=80&w=600', rating: 5, status: 'Sale', weight: '4kg' },
  { id: 6, name: 'Parrot Vitamin Drops', category: 'meds', price: 25, type: 'accessory', image: 'https://images.unsplash.com/photo-1471864190281-a93a3070b6de?auto=format&fit=crop&q=80&w=600', rating: 4.8, status: 'Essential', volume: '100ml' },
];

const REVIEWS = [
  { id: 1, user: 'Sarah K.', text: 'My Ringneck arrived healthy and tamed! Hassan Pet Shop is the best.', rating: 5 },
  { id: 2, user: 'Ali M.', text: 'Fast delivery on the cat food. Great prices.', rating: 5 },
  { id: 3, user: 'John D.', text: 'The Silkie chickens are beautiful. Good packaging.', rating: 4 },
];

// --- COMPONENTS ---

const Header = ({ cartCount, onViewChange, onMenuToggle, isMobileMenuOpen }) => (
  <header className="sticky top-0 z-50 bg-white shadow-md font-sans border-b border-gray-100">
    {/* Utility Bar */}
    <div className="bg-[#0A1B2A] text-white text-xs py-2 px-4 flex justify-between items-center">
      <span className="flex items-center gap-2"><Phone size={14} /> Call: +1 234 567 890</span>
      <span className="hidden sm:inline">Free Shipping on Accessories over $50 🚚</span>
    </div>

    {/* Main Header */}
    <div className="container mx-auto px-4 py-3 flex items-center justify-between">
      {/* Logo */}
      <div 
        className="flex items-center gap-2 cursor-pointer" 
        onClick={() => onViewChange('home')}
      >
        <div className="bg-[#2EC4B6] p-2 rounded-lg text-white">
          <ShieldCheck size={24} />
        </div>
        <div>
          <h1 className="text-2xl font-bold text-[#0A1B2A] leading-none">Hassan</h1>
          <p className="text-xs text-[#2EC4B6] font-semibold tracking-wider">PET SHOP</p>
        </div>
      </div>

      {/* Desktop Nav */}
      <nav className="hidden md:flex items-center gap-8 font-medium text-[#0A1B2A]">
        <button onClick={() => onViewChange('home')} className="hover:text-[#2EC4B6] transition">Home</button>
        <button onClick={() => onViewChange('shop')} className="hover:text-[#2EC4B6] transition">Shop All</button>
        <button onClick={() => onViewChange('about')} className="hover:text-[#2EC4B6] transition">About Us</button>
        <button onClick={() => onViewChange('contact')} className="hover:text-[#2EC4B6] transition">Contact</button>
      </nav>

      {/* Actions */}
      <div className="flex items-center gap-4">
        <Search className="w-6 h-6 text-[#0A1B2A] cursor-pointer hover:text-[#2EC4B6]" />
        <div className="relative cursor-pointer">
          <ShoppingCart className="w-6 h-6 text-[#0A1B2A] hover:text-[#2EC4B6]" />
          {cartCount > 0 && (
            <span className="absolute -top-2 -right-2 bg-[#2EC4B6] text-white text-xs font-bold w-5 h-5 flex items-center justify-center rounded-full">
              {cartCount}
            </span>
          )}
        </div>
        <button 
          className="md:hidden text-[#0A1B2A]"
          onClick={onMenuToggle}
        >
          {isMobileMenuOpen ? <X /> : <Menu />}
        </button>
      </div>
    </div>

    {/* Mobile Menu */}
    {isMobileMenuOpen && (
      <div className="md:hidden bg-white border-t border-gray-100 p-4 flex flex-col gap-4 shadow-xl absolute w-full left-0 top-[100%] text-[#0A1B2A]">
        <button onClick={() => { onViewChange('home'); onMenuToggle(); }} className="text-left font-medium p-2 border-b border-gray-100">Home</button>
        <button onClick={() => { onViewChange('shop'); onMenuToggle(); }} className="text-left font-medium p-2 border-b border-gray-100">Shop All</button>
        <button onClick={() => { onViewChange('about'); onMenuToggle(); }} className="text-left font-medium p-2 border-b border-gray-100">About Us</button>
        <button onClick={() => { onViewChange('contact'); onMenuToggle(); }} className="text-left font-medium p-2">Contact</button>
      </div>
    )}
  </header>
);

const Hero = ({ onShopNow }) => (
  <section className="relative bg-[#0A1B2A] h-[500px] flex items-center">
    <div className="absolute inset-0 overflow-hidden">
      <img 
        src="https://images.unsplash.com/photo-1551024601-564d6d6744f1?auto=format&fit=crop&q=80&w=1920" 
        alt="Hero Background" 
        className="w-full h-full object-cover opacity-30 mix-blend-overlay"
      />
      <div className="absolute inset-0 bg-gradient-to-r from-[#0A1B2A]/90 to-transparent"></div>
    </div>
    
    <div className="container mx-auto px-4 relative z-10 text-white">
      <span className="bg-[#2EC4B6] text-white px-3 py-1 rounded-full text-sm font-bold mb-4 inline-block uppercase tracking-wide shadow-lg">
        New Stock Arrived
      </span>
      <h1 className="text-5xl md:text-6xl font-bold mb-6 leading-tight max-w-2xl">
        Find Your New <br/> <span className="text-[#2EC4B6]">Best Friend</span>
      </h1>
      <p className="text-xl text-[#F8F9FA] mb-8 max-w-xl">
        From talking parrots to exotic chickens, we bring nature's finest companions to your home. Fully vaccinated and health checked.
      </p>
      <div className="flex gap-4">
        <button 
          onClick={onShopNow}
          className="bg-[#2EC4B6] hover:bg-[#25A094] text-white px-8 py-3 rounded-full font-bold text-lg transition flex items-center gap-2 shadow-lg"
        >
          Shop Pets <ChevronRight size={20}/>
        </button>
        <button 
          onClick={onShopNow}
          className="bg-white hover:bg-[#F8F9FA] text-[#0A1B2A] px-8 py-3 rounded-full font-bold text-lg transition shadow-lg"
        >
          View Accessories
        </button>
      </div>
    </div>
  </section>
);

const Categories = ({ onCategoryClick }) => (
  <section className="py-16 bg-white">
    <div className="container mx-auto px-4">
      <h2 className="text-3xl font-bold text-center text-[#0A1B2A] mb-12">Browse by Category</h2>
      <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-6">
        {CATEGORIES.map((cat) => (
          <div 
            key={cat.id} 
            className="group cursor-pointer flex flex-col items-center"
            onClick={() => onCategoryClick(cat.id)}
          >
            <div className="w-32 h-32 md:w-40 md:h-40 rounded-full overflow-hidden border-4 border-gray-100 group-hover:border-[#2EC4B6] transition shadow-lg mb-4 relative">
              <img src={cat.image} alt={cat.name} className="w-full h-full object-cover group-hover:scale-110 transition duration-500" />
            </div>
            <h3 className="font-bold text-[#0A1B2A] text-lg text-center group-hover:text-[#2EC4B6] transition">{cat.name}</h3>
            <span className="text-sm text-gray-500 group-hover:text-[#2EC4B6] transition">{cat.count}</span>
          </div>
        ))}
      </div>
    </div>
  </section>
);

const Features = () => (
  <section className="py-10 bg-[#F8F9FA] border-y border-gray-200">
    <div className="container mx-auto px-4 grid md:grid-cols-3 gap-8">
      <div className="flex items-center gap-4 bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <div className="bg-[#2EC4B6]/10 p-3 rounded-full text-[#2EC4B6]">
          <ShieldCheck size={32} />
        </div>
        <div>
          <h4 className="font-bold text-[#0A1B2A] text-lg">Healthy Pets Guaranteed</h4>
          <p className="text-gray-500 text-sm">Vaccinated & Vet Checked animals.</p>
        </div>
      </div>
      <div className="flex items-center gap-4 bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <div className="bg-[#2EC4B6]/10 p-3 rounded-full text-[#2EC4B6]">
          <Truck size={32} />
        </div>
        <div>
          <h4 className="font-bold text-[#0A1B2A] text-lg">Safe Delivery</h4>
          <p className="text-gray-500 text-sm">Specialized transport for cages & pets.</p>
        </div>
      </div>
      <div className="flex items-center gap-4 bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <div className="bg-[#2EC4B6]/10 p-3 rounded-full text-[#2EC4B6]">
          <MessageCircle size={32} />
        </div>
        <div>
          <h4 className="font-bold text-[#0A1B2A] text-lg">Lifetime Support</h4>
          <p className="text-gray-500 text-sm">Expert advice for your pet's journey.</p>
        </div>
      </div>
    </div>
  </section>
);

const ProductCard = ({ product, onSelect, onAddToCart }) => (
  <div className="bg-white rounded-xl shadow-sm border border-gray-100 hover:shadow-xl hover:border-[#2EC4B6]/30 transition duration-300 overflow-hidden group">
    <div className="relative h-64 overflow-hidden bg-[#F8F9FA] cursor-pointer" onClick={() => onSelect(product)}>
      <img src={product.image} alt={product.name} className="w-full h-full object-cover group-hover:scale-105 transition duration-500" />
      {product.status && (
        <span className="absolute top-3 left-3 bg-[#2EC4B6] text-white text-xs font-bold px-2 py-1 rounded shadow">
          {product.status}
        </span>
      )}
      <button className="absolute bottom-3 right-3 bg-white p-2 rounded-full shadow-lg text-gray-400 hover:text-[#2EC4B6] transition translate-y-12 group-hover:translate-y-0 duration-300">
        <Heart size={20} />
      </button>
    </div>
    
    <div className="p-4">
      <div className="text-xs text-[#2EC4B6] mb-1 uppercase tracking-wide font-semibold">{product.category}</div>
      <h3 
        className="font-bold text-[#0A1B2A] text-lg mb-2 cursor-pointer hover:text-[#2EC4B6] truncate"
        onClick={() => onSelect(product)}
      >
        {product.name}
      </h3>
      
      <div className="flex items-center gap-1 mb-3">
        {[...Array(5)].map((_, i) => (
          <Star key={i} size={14} className={i < Math.floor(product.rating) ? "fill-[#2EC4B6] text-[#2EC4B6]" : "text-gray-200"} />
        ))}
        <span className="text-xs text-gray-500 ml-1">(24)</span>
      </div>

      <div className="flex items-center justify-between mt-4">
        <span className="text-2xl font-bold text-[#2EC4B6]">${product.price}</span>
        {product.type === 'animal' ? (
          <a 
            href={`https://wa.me/123456789?text=I'm interested in the ${product.name}`}
            target="_blank"
            rel="noopener noreferrer"
            className="bg-[#2EC4B6] hover:bg-[#25A094] text-white p-2 px-4 rounded-lg font-medium text-sm transition flex items-center gap-2 shadow"
          >
            <MessageCircle size={16} /> Inquire
          </a>
        ) : (
          <button 
            onClick={(e) => { e.stopPropagation(); onAddToCart(product); }}
            className="bg-[#0A1B2A] hover:bg-[#1C2E3F] text-white p-2 px-4 rounded-lg font-medium text-sm transition flex items-center gap-2 shadow"
          >
            <ShoppingCart size={16} /> Add
          </button>
        )}
      </div>
    </div>
  </div>
);

const ProductDetail = ({ product, onAddToCart, onBack }) => {
  if (!product) return null;

  return (
    <div className="container mx-auto px-4 py-8 animate-fade-in">
      <button onClick={onBack} className="flex items-center text-gray-500 hover:text-[#2EC4B6] mb-6 font-medium">
        <ChevronRight className="rotate-180" size={20} /> Back to Shop
      </button>

      <div className="grid md:grid-cols-2 gap-12 bg-white rounded-2xl p-6 md:p-8 shadow-sm border border-gray-100">
        {/* Image Gallery */}
        <div className="space-y-4">
          <div className="aspect-square rounded-2xl overflow-hidden bg-[#F8F9FA] border border-gray-200">
            <img src={product.image} alt={product.name} className="w-full h-full object-cover" />
          </div>
          <div className="grid grid-cols-4 gap-4">
            {[1,2,3].map(i => (
              <div key={i} className="aspect-square rounded-lg bg-[#F8F9FA] overflow-hidden border border-gray-200 hover:border-[#2EC4B6] cursor-pointer">
                <img src={product.image} alt="thumbnail" className="w-full h-full object-cover opacity-70 hover:opacity-100" />
              </div>
            ))}
          </div>
        </div>

        {/* Product Info */}
        <div className="flex flex-col">
          <div className="mb-2">
            <span className="bg-[#2EC4B6]/10 text-[#2EC4B6] text-xs font-bold px-2 py-1 rounded uppercase">
              {product.type === 'animal' ? 'Live Animal' : 'In Stock'}
            </span>
          </div>
          <h1 className="text-3xl md:text-4xl font-bold text-[#0A1B2A] mb-2">{product.name}</h1>
          <div className="flex items-center gap-4 mb-6">
            <div className="flex text-[#2EC4B6] text-sm">
               <Star className="fill-current" /> <Star className="fill-current" /> <Star className="fill-current" /> <Star className="fill-current" /> <Star className="fill-current" />
            </div>
            <span className="text-gray-400 text-sm">Verified Product</span>
          </div>

          <div className="text-3xl font-bold text-[#2EC4B6] mb-6">${product.price}</div>

          <p className="text-gray-600 leading-relaxed mb-8">
            This {product.name} is one of our finest selections. 
            {product.type === 'animal' 
              ? ' Raised with care, fully vaccinated, and ready for a loving home. We provide a full health certificate upon purchase.' 
              : ' Made with high-quality materials to ensure safety and durability for your beloved pets.'}
          </p>

          {/* Attributes */}
          <div className="bg-[#F8F9FA] rounded-xl p-6 mb-8 border border-gray-100">
            <h3 className="font-bold text-[#0A1B2A] mb-4 text-sm uppercase tracking-wide">Product Details</h3>
            <div className="grid grid-cols-2 gap-y-4 text-sm">
              <div className="text-gray-500">Category:</div>
              <div className="font-medium capitalize text-[#0A1B2A]">{product.category}</div>
              
              {product.age && (
                <>
                  <div className="text-gray-500">Age:</div>
                  <div className="font-medium text-[#0A1B2A]">{product.age}</div>
                </>
              )}
              {product.gender && (
                <>
                  <div className="text-gray-500">Gender:</div>
                  <div className="font-medium text-[#0A1B2A]">{product.gender}</div>
                </>
              )}
              {product.specs && (
                <>
                  <div className="text-gray-500">Dimensions:</div>
                  <div className="font-medium text-[#0A1B2A]">{product.specs}</div>
                </>
              )}
            </div>
          </div>

          {/* Actions */}
          <div className="mt-auto">
            {product.type === 'animal' ? (
              <div className="space-y-3">
                <a 
                  href="https://wa.me/123456789" 
                  target="_blank"
                  rel="noopener noreferrer"
                  className="w-full bg-[#2EC4B6] hover:bg-[#25A094] text-white font-bold py-4 rounded-xl flex items-center justify-center gap-3 transition shadow-lg shadow-[#2EC4B6]/20"
                >
                  <MessageCircle size={24} /> Chat to Buy on WhatsApp
                </a>
                <p className="text-center text-xs text-gray-500">
                  <ShieldCheck size={12} className="inline mr-1" />
                  Live animals require a brief consultation before purchase.
                </p>
              </div>
            ) : (
              <button 
                onClick={() => onAddToCart(product)}
                className="w-full bg-[#0A1B2A] hover:bg-[#1C2E3F] text-white font-bold py-4 rounded-xl flex items-center justify-center gap-3 transition shadow-lg shadow-[#0A1B2A]/20"
              >
                <ShoppingCart size={24} /> Add to Cart
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

const About = () => (
  <div className="container mx-auto px-4 py-16 bg-white">
    <div className="max-w-4xl mx-auto text-center mb-16">
      <h1 className="text-4xl font-bold text-[#0A1B2A] mb-6">Where Passion Meets Pets</h1>
      <p className="text-xl text-gray-600 leading-relaxed">
        Founded in 2015, Hassan Pet Shop started with a single pair of Macaws. Today, we are the region's most trusted source for exotic birds, fancy chickens, and premium pet supplies.
      </p>
    </div>

    <div className="grid md:grid-cols-2 gap-12 items-center mb-20">
      <img src="https://images.unsplash.com/photo-1551730459-92db2a308d6a?auto=format&fit=crop&q=80&w=800" alt="Shop Owner" className="rounded-2xl shadow-xl" />
      <div>
        <h2 className="text-2xl font-bold text-[#0A1B2A] mb-4">Our Commitment</h2>
        <div className="space-y-6">
          <div className="flex gap-4">
            <div className="bg-[#2EC4B6]/10 p-3 rounded-lg h-fit text-[#2EC4B6]"><Heart /></div>
            <div>
              <h3 className="font-bold text-lg text-[#0A1B2A]">Ethical Sourcing</h3>
              <p className="text-gray-600">We strictly oppose puppy mills and illegal poaching. All our animals come from certified breeders.</p>
            </div>
          </div>
          <div className="flex gap-4">
            <div className="bg-[#2EC4B6]/10 p-3 rounded-lg h-fit text-[#2EC4B6]"><ShieldCheck /></div>
            <div>
              <h3 className="font-bold text-lg text-[#0A1B2A]">Health First</h3>
              <p className="text-gray-600">Every animal undergoes a 14-day quarantine and health check by our specialized vet partners.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
);

const Contact = () => (
  <div className="bg-[#F8F9FA] py-16">
    <div className="container mx-auto px-4">
      <div className="text-center mb-12">
        <h1 className="text-3xl font-bold text-[#0A1B2A] mb-2">Get in Touch</h1>
        <p className="text-gray-600">Visit our store or send us a message.</p>
      </div>

      <div className="grid md:grid-cols-2 gap-8 max-w-5xl mx-auto">
        {/* Info Card */}
        <div className="bg-[#0A1B2A] text-white p-8 rounded-2xl shadow-xl relative overflow-hidden">
          <div className="relative z-10 space-y-8">
            <div>
              <h3 className="text-[#2EC4B6] text-sm font-bold uppercase tracking-wider mb-2">Store Location</h3>
              <p className="text-2xl font-bold flex gap-3">
                <MapPin className="shrink-0" /> 123 Pet Street, Animal City, Country
              </p>
            </div>
            <div>
              <h3 className="text-[#2EC4B6] text-sm font-bold uppercase tracking-wider mb-2">WhatsApp / Phone</h3>
              <p className="text-2xl font-bold flex gap-3">
                <Phone className="shrink-0" /> +1 234 567 890
              </p>
            </div>
            <div>
              <h3 className="text-[#2EC4B6] text-sm font-bold uppercase tracking-wider mb-2">Opening Hours</h3>
              <p className="text-lg">Mon - Sat: 9:00 AM - 9:00 PM</p>
              <p className="text-lg">Sunday: 11:00 AM - 6:00 PM</p>
            </div>
          </div>
          {/* Decorative Circle */}
          <div className="absolute -bottom-20 -right-20 w-64 h-64 bg-[#2EC4B6] rounded-full opacity-20"></div>
        </div>

        {/* Form */}
        <div className="bg-white p-8 rounded-2xl shadow-sm border border-gray-100">
          <form className="space-y-4">
            <div>
              <label className="block text-sm font-bold text-[#0A1B2A] mb-1">Your Name</label>
              <input type="text" className="w-full bg-[#F8F9FA] border border-gray-200 rounded-lg p-3 focus:outline-none focus:border-[#2EC4B6] transition" placeholder="John Doe" />
            </div>
            <div>
              <label className="block text-sm font-bold text-[#0A1B2A] mb-1">Phone Number</label>
              <input type="tel" className="w-full bg-[#F8F9FA] border border-gray-200 rounded-lg p-3 focus:outline-none focus:border-[#2EC4B6] transition" placeholder="+1..." />
            </div>
            <div>
              <label className="block text-sm font-bold text-[#0A1B2A] mb-1">Interested In</label>
              <select className="w-full bg-[#F8F9FA] border border-gray-200 rounded-lg p-3 focus:outline-none focus:border-[#2EC4B6] transition">
                <option>Buying a Pet</option>
                <option>Accessories / Feed</option>
                <option>Vet Advice</option>
              </select>
            </div>
            <div>
              <label className="block text-sm font-bold text-[#0A1B2A] mb-1">Message</label>
              <textarea className="w-full bg-[#F8F9FA] border border-gray-200 rounded-lg p-3 h-32 focus:outline-none focus:border-[#2EC4B6] transition" placeholder="How can we help?"></textarea>
            </div>
            <button className="w-full bg-[#0A1B2A] hover:bg-[#1C2E3F] text-white font-bold py-3 rounded-lg transition shadow-lg">
              Send Message
            </button>
          </form>
        </div>
      </div>
    </div>
  </div>
);

const Footer = () => (
  <footer className="bg-[#0A1B2A] text-white pt-16 pb-8">
    <div className="container mx-auto px-4">
      <div className="grid md:grid-cols-4 gap-8 mb-12">
        <div className="col-span-1 md:col-span-1">
          <h2 className="text-2xl font-bold mb-4 flex items-center gap-2"><ShieldCheck className="text-[#2EC4B6] fill-white" /> Hassan Pet Shop</h2>
          <p className="text-gray-400 text-sm leading-relaxed mb-6">
            Your premier destination for exotic pets, quality nutrition, and trusted care supplies.
          </p>
          <div className="flex gap-4">
            <a href="#" className="bg-gray-800 p-2 rounded-full hover:bg-[#2EC4B6] transition"><Facebook size={18} /></a>
            <a href="#" className="bg-gray-800 p-2 rounded-full hover:bg-[#2EC4B6] transition"><Instagram size={18} /></a>
          </div>
        </div>

        <div>
          <h3 className="font-bold text-lg mb-4">Quick Links</h3>
          <ul className="space-y-2 text-gray-400 text-sm">
            <li><a href="#" className="hover:text-[#2EC4B6]">Parrots & Birds</a></li>
            <li><a href="#" className="hover:text-[#2EC4B6]">Cats & Kittens</a></li>
            <li><a href="#" className="hover:text-[#2EC4B6]">Exotic Chickens</a></li>
            <li><a href="#" className="hover:text-[#2EC4B6]">Medicine & Health</a></li>
          </ul>
        </div>

        <div>
          <h3 className="font-bold text-lg mb-4">Customer Care</h3>
          <ul className="space-y-2 text-gray-400 text-sm">
            <li><a href="#" className="hover:text-[#2EC4B6]">Shipping Policy</a></li>
            <li><a href="#" className="hover:text-[#2EC4B6]">Live Arrival Guarantee</a></li>
            <li><a href="#" className="hover:text-[#2EC4B6]">Returns & Refunds</a></li>
            <li><a href="#" className="hover:text-[#2EC4B6]">Track Order</a></li>
          </ul>
        </div>

        <div>
          <h3 className="font-bold text-lg mb-4">Newsletter</h3>
          <p className="text-gray-400 text-sm mb-4">Subscribe for care tips and new arrival alerts.</p>
          <div className="flex">
            <input type="email" placeholder="Your email" className="bg-gray-800 text-white p-2 rounded-l-lg w-full focus:outline-none text-sm placeholder-gray-500" />
            <button className="bg-[#2EC4B6] px-4 rounded-r-lg hover:bg-[#25A094] transition">Go</button>
          </div>
        </div>
      </div>
      
      <div className="border-t border-gray-800 pt-8 text-center text-gray-500 text-sm">
        &copy; 2024 Hassan Pet Shop. All rights reserved.
      </div>
    </div>
  </footer>
);

// --- MAIN APP ---

const App = () => {
  const [currentView, setCurrentView] = useState('home');
  const [selectedProduct, setSelectedProduct] = useState(null);
  const [cart, setCart] = useState([]);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [activeCategory, setActiveCategory] = useState(null);

  const addToCart = (product) => {
    setCart([...cart, product]);
    alert(`${product.name} added to cart!`);
  };

  const navigateToProduct = (product) => {
    setSelectedProduct(product);
    setCurrentView('product');
    window.scrollTo(0, 0);
  };

  const navigateToShop = (category = null) => {
    setActiveCategory(category);
    setCurrentView('shop');
    window.scrollTo(0, 0);
  };

  const renderView = () => {
    switch(currentView) {
      case 'home':
        return (
          <>
            <Hero onShopNow={() => navigateToShop()} />
            <Features />
            <Categories onCategoryClick={navigateToShop} />
            
            {/* Featured Section */}
            <section className="py-16 bg-white">
              <div className="container mx-auto px-4">
                <div className="flex justify-between items-end mb-8">
                  <div>
                    <h2 className="text-3xl font-bold text-[#0A1B2A]">Live Now</h2>
                    <p className="text-gray-500">New arrivals ready for adoption</p>
                  </div>
                  <button onClick={() => navigateToShop()} className="text-[#2EC4B6] font-bold hover:underline">View All</button>
                </div>
                <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
                  {PRODUCTS.slice(0, 4).map(product => (
                    <ProductCard 
                      key={product.id} 
                      product={product} 
                      onSelect={navigateToProduct}
                      onAddToCart={addToCart}
                    />
                  ))}
                </div>
              </div>
            </section>

            {/* Testimonials */}
            <section className="py-16 bg-[#F8F9FA]">
              <div className="container mx-auto px-4">
                <h2 className="text-3xl font-bold text-center text-[#0A1B2A] mb-12">Happy Pet Parents</h2>
                <div className="grid md:grid-cols-3 gap-8">
                  {REVIEWS.map(review => (
                    <div key={review.id} className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
                      <div className="flex text-[#2EC4B6] mb-4">
                         {[...Array(review.rating)].map((_, i) => <Star key={i} size={16} className="fill-current" />)}
                      </div>
                      <p className="text-gray-600 mb-4">"{review.text}"</p>
                      <p className="font-bold text-[#0A1B2A]">- {review.user}</p>
                    </div>
                  ))}
                </div>
              </div>
            </section>
          </>
        );
      
      case 'shop':
        const filteredProducts = activeCategory 
          ? PRODUCTS.filter(p => p.category === activeCategory)
          : PRODUCTS;
          
        return (
          <div className="container mx-auto px-4 py-8 flex gap-8">
            {/* Sidebar (Visual Only for Demo) */}
            <div className="hidden lg:block w-64 shrink-0 space-y-8">
               <div>
                 <h3 className="font-bold text-lg text-[#0A1B2A] mb-4 flex items-center gap-2"><Filter size={18}/> Filters</h3>
                 <div className="space-y-2">
                   {CATEGORIES.map(cat => (
                     <div 
                        key={cat.id} 
                        onClick={() => setActiveCategory(cat.id === activeCategory ? null : cat.id)}
                        className={`cursor-pointer p-2 rounded hover:bg-[#F8F9FA] transition ${activeCategory === cat.id ? 'bg-[#F8F9FA] text-[#2EC4B6] font-bold' : 'text-gray-600'}`}
                      >
                       {cat.name}
                     </div>
                   ))}
                 </div>
               </div>
            </div>

            <div className="flex-1">
              <h1 className="text-3xl font-bold mb-8 capitalize text-[#0A1B2A]">{activeCategory ? CATEGORIES.find(c => c.id === activeCategory)?.name : 'All Products'}</h1>
              <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
                {filteredProducts.map(product => (
                  <ProductCard 
                    key={product.id} 
                    product={product} 
                    onSelect={navigateToProduct}
                    onAddToCart={addToCart}
                  />
                ))}
              </div>
            </div>
          </div>
        );

      case 'product':
        return (
          <ProductDetail 
            product={selectedProduct} 
            onAddToCart={addToCart} 
            onBack={() => setCurrentView('shop')}
          />
        );

      case 'about':
        return <About />;
      
      case 'contact':
        return <Contact />;

      default:
        return null;
    }
  };

  return (
    <div className="min-h-screen bg-white font-sans text-gray-900">
      <Header 
        cartCount={cart.length} 
        onViewChange={(view) => { setCurrentView(view); window.scrollTo(0,0); }} 
        onMenuToggle={() => setMobileMenuOpen(!mobileMenuOpen)}
        isMobileMenuOpen={mobileMenuOpen}
      />
      
      <main>
        {renderView()}
      </main>

      <Footer />

      {/* Floating WhatsApp Button */}
      <a 
        href="https://wa.me/123456789"
        target="_blank"
        rel="noopener noreferrer"
        className="fixed bottom-6 right-6 bg-[#2EC4B6] text-white p-4 rounded-full shadow-2xl hover:bg-[#25A094] transition z-50 animate-bounce"
        title="Chat on WhatsApp"
      >
        <MessageCircle size={32} />
      </a>
    </div>
  );
};

export default App;